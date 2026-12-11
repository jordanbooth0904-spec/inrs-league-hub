/* INRS League Hub sign-in helper (Cloudflare Worker).
   /login     -> sends the visitor to Discord's sign-in page (only asks for their name and avatar)
   /callback  -> Discord sends them back here; we look up who they are and send them back to the site with a
                 one-time Firebase sign-in token. The site swaps it for a normal Firebase login.
   Secrets (Worker > Settings > Variables, type "Secret"):
     DISCORD_CLIENT_ID, DISCORD_CLIENT_SECRET   from the Discord Developer Portal app
     FIREBASE_CLIENT_EMAIL, FIREBASE_PRIVATE_KEY from a Firebase service account JSON key
     SITE_URL   e.g. https://inrs.page/
     PROTESTS_WEBHOOK (secret, optional)  a Discord webhook in a staff FORUM channel for protests and appeals;
                 if it isn't set, they go to APPS_WEBHOOK.
     APPS_WEBHOOK (secret, optional)  a Discord webhook in a FORUM channel. Each league application gets its own
                 post (thread) there; later edits and admin status changes are added to that thread.
   /calendar/cup.ics, /calendar/trucks.ics, /calendar/all.ics -> subscribable race calendars, built on request from
                 the site's schedule plus the Admin tab's schedule edits (public data only; cached 15 minutes).
   /app-notify -> the site calls this after someone applies or an admin saves a review. The worker reads the
                 application from the database itself (so nothing posted can be faked by the caller) and only posts
                 when something actually changed since the last post.                                         */
const DB = "https://inrs-league-hub-default-rtdb.firebaseio.com";
export default {
  async fetch(req, env) {
    const u = new URL(req.url);
    const site = String(env.SITE_URL || "").replace(/#.*$/, "");
    const back = (frag) => Response.redirect(site + "#" + frag, 302);
    const origin = new URL(site || "https://inrs.page/").origin;
    const cors = { "Access-Control-Allow-Origin": origin, "Access-Control-Allow-Methods": "POST, OPTIONS", "Access-Control-Allow-Headers": "Content-Type" };
    const cal = u.pathname.match(/^\/calendar\/(cup|trucks|all)\.ics$/);
    if (cal) {
      try {
        return new Response(await calendar(site, cal[1]), { status: 200, headers: { "Content-Type": "text/calendar; charset=utf-8", "Cache-Control": "public, max-age=900", "Access-Control-Allow-Origin": "*" } });
      } catch (e) {
        return new Response("Calendar unavailable", { status: 503 });
      }
    }
    if (u.pathname === "/protest-notify") {
      if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: cors });
      try {
        const out = await protestNotify(env, await req.json());
        return new Response(JSON.stringify(out), { status: 200, headers: { ...cors, "Content-Type": "application/json" } });
      } catch (e) {
        return new Response(JSON.stringify({ ok: false, error: String(e.message || e).slice(0, 200) }), { status: 200, headers: { ...cors, "Content-Type": "application/json" } });
      }
    }
    if (u.pathname === "/app-notify") {
      if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: cors });
      try {
        const out = await appNotify(env, await req.json());
        return new Response(JSON.stringify(out), { status: 200, headers: { ...cors, "Content-Type": "application/json" } });
      } catch (e) {
        return new Response(JSON.stringify({ ok: false, error: String(e.message || e).slice(0, 200) }), { status: 200, headers: { ...cors, "Content-Type": "application/json" } });
      }
    }
    try {
      if (u.pathname === "/login") {
        const state = u.searchParams.get("state") || "";
        if (!/^[a-z0-9]{8,64}$/i.test(state)) return new Response("Bad request", { status: 400 });
        const q = new URLSearchParams({ client_id: env.DISCORD_CLIENT_ID, redirect_uri: u.origin + "/callback",
          response_type: "code", scope: "identify", state, prompt: "none" });
        return Response.redirect("https://discord.com/oauth2/authorize?" + q, 302);
      }
      if (u.pathname === "/callback") {
        const code = u.searchParams.get("code"), state = u.searchParams.get("state") || "";
        if (!code || !/^[a-z0-9]{8,64}$/i.test(state)) return back("signin-error");
        const tr = await fetch("https://discord.com/api/oauth2/token", {
          method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" },
          body: new URLSearchParams({ client_id: env.DISCORD_CLIENT_ID, client_secret: env.DISCORD_CLIENT_SECRET,
            grant_type: "authorization_code", code, redirect_uri: u.origin + "/callback" }) });
        if (!tr.ok) return back("signin-error");
        const tok = await tr.json();
        const ur = await fetch("https://discord.com/api/users/@me", { headers: { Authorization: "Bearer " + tok.access_token } });
        if (!ur.ok) return back("signin-error");
        const me = await ur.json();
        const name = String(me.global_name || me.username || "Driver").slice(0, 40);
        const avatar = me.avatar ? "https://cdn.discordapp.com/avatars/" + me.id + "/" + me.avatar + ".png?size=64" : "";
        const ct = await customToken(env, "discord:" + me.id, { dname: name, davatar: avatar });
        return back("signin=" + encodeURIComponent(ct) + "&state=" + encodeURIComponent(state));
      }
      return new Response("INRS sign-in helper", { status: 200 });
    } catch (e) {
      return back("signin-error");
    }
  },
};

const b64u = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const b64uStr = (s) => b64u(new TextEncoder().encode(s));

/* Firebase custom token: a JWT signed with the service account key (RS256). Valid for 1 hour, used once. */
async function customToken(env, uid, claims) {
  const pem = String(env.FIREBASE_PRIVATE_KEY).replace(/\\n/g, "\n").replace(/-----[^-]+-----/g, "").replace(/\s+/g, "");
  const der = Uint8Array.from(atob(pem), (c) => c.charCodeAt(0));
  const key = await crypto.subtle.importKey("pkcs8", der, { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["sign"]);
  const now = Math.floor(Date.now() / 1000);
  const body = { iss: env.FIREBASE_CLIENT_EMAIL, sub: env.FIREBASE_CLIENT_EMAIL,
    aud: "https://identitytoolkit.googleapis.com/google.identity.identitytoolkit.v1.IdentityToolkit",
    iat: now, exp: now + 3600, uid, claims };
  const head = b64uStr(JSON.stringify({ alg: "RS256", typ: "JWT" })) + "." + b64uStr(JSON.stringify(body));
  const sig = await crypto.subtle.sign("RSASSA-PKCS1-v1_5", key, new TextEncoder().encode(head));
  return head + "." + b64u(sig);
}

/* ---------- league applications -> Discord forum threads ---------- */
async function googleToken(env) {
  const pem = String(env.FIREBASE_PRIVATE_KEY).replace(/\\n/g, "\n").replace(/-----[^-]+-----/g, "").replace(/\s+/g, "");
  const der = Uint8Array.from(atob(pem), (c) => c.charCodeAt(0));
  const key = await crypto.subtle.importKey("pkcs8", der, { name: "RSASSA-PKCS1-v1_5", hash: "SHA-256" }, false, ["sign"]);
  const now = Math.floor(Date.now() / 1000);
  const body = { iss: env.FIREBASE_CLIENT_EMAIL, scope: "https://www.googleapis.com/auth/firebase.database https://www.googleapis.com/auth/userinfo.email",
    aud: "https://oauth2.googleapis.com/token", iat: now, exp: now + 3600 };
  const head = b64uStr(JSON.stringify({ alg: "RS256", typ: "JWT" })) + "." + b64uStr(JSON.stringify(body));
  const sig = await crypto.subtle.sign("RSASSA-PKCS1-v1_5", key, new TextEncoder().encode(head));
  const r = await fetch("https://oauth2.googleapis.com/token", { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: new URLSearchParams({ grant_type: "urn:ietf:params:oauth:grant-type:jwt-bearer", assertion: head + "." + b64u(sig) }) });
  if (!r.ok) throw new Error("google token " + r.status);
  return (await r.json()).access_token;
}
async function dbGet(tok, path) { const r = await fetch(DB + "/" + path + ".json?access_token=" + tok); if (!r.ok) throw new Error("db read " + r.status); return r.json(); }
async function dbPut(tok, path, v) { const r = await fetch(DB + "/" + path + ".json?access_token=" + tok, { method: "PUT", body: JSON.stringify(v) }); if (!r.ok) throw new Error("db write " + r.status); }
const STATUS = { "": "New", reviewing: "Under review", accepted: "Accepted", waitlist: "Waitlisted", declined: "Not accepted" };
const COLOR = { "": 0xf5c542, reviewing: 0x4aa3ff, accepted: 0x3ecf8e, waitlist: 0x8a8f98, declined: 0xff6b6b };
const clip = (s, n) => { s = String(s == null ? "" : s); return s.length > n ? s.slice(0, n - 1) + "…" : s; };
async function hook(env, q, payload, url) {
  url = url || env.APPS_WEBHOOK;
  for (let t = 0; t < 3; t++) {
    const r = await fetch(url + (url.includes("?") ? "&" : "?") + "wait=true" + q, { method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify(Object.assign({ username: "INRS Applications", allowed_mentions: { parse: [] } }, payload)) });
    if (r.status === 429) { const j = await r.json().catch(() => ({})); await new Promise((res) => setTimeout(res, Math.min(5000, 1000 * (j.retry_after || 1)))); continue; }
    if (!r.ok) throw new Error("discord " + r.status + " " + clip(await r.text(), 120));
    return r.json();
  }
  throw new Error("discord rate limited");
}
function answerEmbeds(form, app, title, color) {
  const qs = Array.isArray(form && form.questions) ? form.questions : [];
  const a = app.answers || {}, seen = new Set(), parts = [];
  const add = (label, v) => { if (v === undefined || v === null || v === "") return; parts.push("**" + clip(label, 200) + "**\n" + clip(v === true ? "Yes" : v, 1500)); };
  qs.forEach((q) => { seen.add(q.id); add(q.label, a[q.id]); });
  Object.keys(a).forEach((k) => { if (!seen.has(k)) add(k, a[k]); });
  const embeds = []; let cur = "";
  parts.forEach((p) => { if ((cur + "\n\n" + p).length > 3900) { embeds.push(cur); cur = p; } else cur = cur ? cur + "\n\n" + p : p; });
  if (cur) embeds.push(cur);
  return embeds.slice(0, 4).map((d, i) => ({ title: i ? undefined : title, description: d, color }));
}
async function appNotify(env, b) {
  if (!env.APPS_WEBHOOK) return { ok: false, error: "APPS_WEBHOOK not set" };
  const form = String((b && b.form) || ""), uid = String((b && b.uid) || "");
  if (!/^[\w-]{1,20}$/.test(form) || !/^discord:\d{5,30}$/.test(uid)) return { ok: false, error: "bad request" };
  const tok = await googleToken(env);
  const [app, rev, pub, posted, f] = await Promise.all([dbGet(tok, "applications/" + form + "/" + uid), dbGet(tok, "appReviews/" + form + "/" + uid),
    dbGet(tok, "appStatus/" + form + "/" + uid), dbGet(tok, "appDiscord/" + form + "/" + uid), dbGet(tok, "site/appForm")]);
  if (!app || !app.answers) return { ok: true, skipped: "no application" };
  const a = app.answers, did = uid.slice(8), status = (rev && rev.status) || "", rec = posted || {};
  const who = clip(a.name || app.name || "Applicant", 60);
  const head = "Discord: <@" + did + "> (" + clip(app.name, 60) + ") · submitted <t:" + Math.floor((app.at || Date.now()) / 1000) + ":f>";
  let did1 = false;
  if (!rec.thread) {
    const tn = clip([who, a.series, a.tier && String(a.tier).replace(/\s*\(.*\)/, "")].filter(Boolean).join(" · "), 95);
    const m = await hook(env, "", { thread_name: tn, content: head, embeds: answerEmbeds(f, app, "Application: " + who, COLOR[""]) });
    rec.thread = m.channel_id; rec.updated = app.updated || app.at || 0; rec.status = ""; did1 = true;
  } else if ((app.updated || 0) > (rec.updated || 0)) {
    await hook(env, "&thread_id=" + rec.thread, { content: "✏️ **Answers updated** <t:" + Math.floor(app.updated / 1000) + ":R>", embeds: answerEmbeds(f, app, "Updated application: " + who, COLOR[""]) });
    rec.updated = app.updated; did1 = true;
  }
  const sig = status + "|" + ((pub && pub.msg) || "") + "|" + ((rev && rev.note) || "");
  if (rev && sig !== (rec.statusSig || "|" + "|")) {
    const lines = ["**Status: " + (STATUS[status] || status || "New") + "**"];
    if (pub && pub.msg) lines.push("Message to applicant: " + clip(pub.msg, 600));
    if (rev.note) lines.push("Admin note: " + clip(rev.note, 600));
    if (rev.by) lines.push("By <@" + String(rev.by).replace(/^discord:/, "") + ">");
    await hook(env, "&thread_id=" + rec.thread, { embeds: [{ description: lines.join("\n"), color: COLOR[status] || COLOR[""] }] });
    rec.statusSig = sig; rec.status = status; did1 = true;
  }
  if (did1) { rec.at = Date.now(); await dbPut(tok, "appDiscord/" + form + "/" + uid, rec); }
  return { ok: true, posted: did1, thread: rec.thread };
}

/* ---------- protests and appeals -> Discord forum threads ---------- */
const PSTATUS = { "": "Received", reviewing: "Under review", upheld: "Upheld", denied: "Denied", closed: "Closed" };
async function protestNotify(env, b) {
  const url = env.PROTESTS_WEBHOOK || env.APPS_WEBHOOK;
  if (!url) return { ok: false, error: "PROTESTS_WEBHOOK not set" };
  const season = String((b && b.season) || ""), uid = String((b && b.uid) || ""), id = String((b && b.id) || "");
  if (!/^(cup|trucks|xfinity)-20\d\d$/.test(season) || !/^discord:\d{5,30}$/.test(uid) || !/^[a-z0-9]{4,20}$/.test(id)) return { ok: false, error: "bad request" };
  const tok = await googleToken(env), base = season + "/" + uid + "/" + id;
  const [p, rev, posted, races] = await Promise.all([dbGet(tok, "protests/" + base), dbGet(tok, "protestReviews/" + base), dbGet(tok, "protestDiscord/" + base), Promise.resolve(null)]);
  if (!p || !p.text) return { ok: true, skipped: "no filing" };
  const rec = posted || {}, did = uid.slice(8), kind = p.type === "appeal" ? "Appeal" : "Protest";
  let changed = false;
  if (!rec.thread) {
    const title = clip(kind + " · " + (p.name || "driver") + " · " + season.replace("-", " ") + " " + (p.raceLabel || p.race || "") + (p.against ? " · " + p.against : ""), 95);
    const lines = ["From <@" + did + "> (" + clip(p.name, 60) + ") · filed <t:" + Math.floor((p.at || Date.now()) / 1000) + ":f>",
      "**Race:** " + clip(p.raceLabel || p.race, 60) + (p.lap ? " · lap " + clip(p.lap, 10) : ""), p.against ? "**" + (p.type === "appeal" ? "Penalty" : "Driver") + ":** " + clip(p.against, 80) : "",
      "**Replay:** " + (p.replay ? clip(p.replay, 400) : "none given")].filter(Boolean);
    const m = await hook(env, "", { thread_name: title, content: lines.join("\n"), embeds: [{ title: kind, description: clip(p.text, 3900), color: 0xf5c542 }] }, url);
    rec.thread = m.channel_id; changed = true;
  }
  const sig = rev ? (rev.status || "") + "|" + (rev.decision || "") : "";
  if (rev && sig !== (rec.sig || "")) {
    await hook(env, "&thread_id=" + rec.thread, { embeds: [{ description: "**Status: " + (PSTATUS[rev.status || ""] || rev.status) + "**" + (rev.decision ? "\nDecision: " + clip(rev.decision, 900) : "") + (rev.by ? "\nBy <@" + String(rev.by).replace(/^discord:/, "") + ">" : ""),
      color: rev.status === "upheld" ? 0x3ecf8e : rev.status === "denied" ? 0xff6b6b : 0x4aa3ff }] }, url);
    rec.sig = sig; changed = true;
  }
  if (changed) { rec.at = Date.now(); await dbPut(tok, "protestDiscord/" + base, rec); }
  return { ok: true, posted: changed, thread: rec.thread };
}

/* ---------- race calendar (iCalendar) ---------- */
async function calendar(site, which) {
  const base = new URL(site || "https://inrs.page/").href.replace(/\/?$/, "/");
  const idx = await (await fetch(base + "data/seasons.json", { cf: { cacheTtl: 300 } })).json();
  const ov = await (await fetch(DB + "/site/overrides.json")).json().catch(() => null) || {};
  const want = which === "all" ? ["cup", "trucks"] : [which];
  const ev = [], stamp = new Date().toISOString().replace(/[-:]/g, "").replace(/\.\d+/, "");
  for (const ser of want) {
    const L = idx.seasons.filter((x) => x.series === ser).sort((a, b) => b.year - a.year);
    const cur = L.find((x) => x.main) || L[0];
    if (!cur) continue;
    const D = await (await fetch(base + (cur.file || "data.json"), { cf: { cacheTtl: 300 } })).json();
    const key = ser + "-" + cur.year, O = ov[key] || {}, label = ser === "cup" ? "INRS Cup" : "INRS Trucks";
    let races = (D.races || []).map((r) => Object.assign({}, r, O[r.id] || {}));
    Object.entries(O).forEach(([id, v]) => { if (v && v.added && !races.some((r) => r.id === id)) races.push(Object.assign({ id }, v)); });
    races = races.filter((r) => r && !r.removed && r.date && !isNaN(new Date(r.date)));
    for (const r of races) {
      const t0 = new Date(r.date), t1 = new Date(t0.getTime() + 150 * 60000);
      const z = (d) => d.toISOString().replace(/[-:]/g, "").replace(/\.\d+/, "");
      const trk = String(r.track || "TBA").replace(/\s+(Oval|Single Pit Roads|Cup|Classic|NASCAR West|Oval w\/open dogleg)$/i, "");
      const sum = label + " · Rd " + (r.round ?? "?") + " · " + trk + (r.name ? " (" + r.name + ")" : "");
      const desc = ["Practice 8:00 PM ET, qualifying 8:50, green flag 9:00.", r.laps ? r.laps + " laps" + (r.stageLap ? ", stage lap " + r.stageLap : "") : "", r.note || "", r.status === "complete" ? "Final." : "", "Results and standings: " + base].filter(Boolean).join("\n");
      ev.push(...["BEGIN:VEVENT", "UID:" + key + "-" + r.id + "@inrs.page", "DTSTAMP:" + stamp, "DTSTART:" + z(t0), "DTEND:" + z(t1), "SUMMARY:" + ics(sum), "DESCRIPTION:" + ics(desc), "LOCATION:" + ics("iRacing · " + (r.track || "")), "URL:" + base + "#schedule", "END:VEVENT"]);
    }
  }
  const name = which === "all" ? "INRS League" : which === "cup" ? "INRS Cup Series" : "INRS Truck Series";
  return ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//INRS//League Hub//EN", "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "X-WR-CALNAME:" + ics(name), "X-WR-TIMEZONE:America/New_York", "REFRESH-INTERVAL;VALUE=DURATION:PT6H", "X-PUBLISHED-TTL:PT6H"].concat(ev, ["END:VCALENDAR"]).map(fold).join("\r\n") + "\r\n";
}
function ics(s) { return String(s).replace(/\\/g, "\\\\").replace(/;/g, "\\;").replace(/,/g, "\\,").replace(/\r?\n/g, "\\n"); }
function fold(line) { const out = []; while (line.length > 60) { out.push(line.slice(0, 60)); line = " " + line.slice(60); } out.push(line); return out.join("\r\n"); }  // 60 chars keeps each line under 75 bytes even with "·"
