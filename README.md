# Stay-In-Touch Tracker

A personal notebook for staying in touch with the people you care about —
not a CRM. Built the same way as FitTrack: a single static HTML/CSS/JS page
(no build step), Firebase Firestore for cross-device sync, deployed as a
GitHub Pages site, installable as a PWA on your phone.

## One-time setup (do this before it works)

The app ships with a placeholder `firebaseConfig` in `index.html` — it won't
sync anywhere until you create a Firebase project and drop in the real
values.

1. Go to <https://console.firebase.google.com/> → **Add project** → name it
   something like `stay-in-touch` (or whatever you like) → you can decline
   Google Analytics, it's not needed → Create.
2. In the new project, open **Build → Firestore Database** → **Create
   database** → pick a region close to you → start in **production mode**
   (we'll paste our own rules next).
3. Go to the **Rules** tab of Firestore and replace the contents with what's
   in [`firestore.rules`](./firestore.rules) in this folder, then **Publish**.
4. Go to **Project settings** (gear icon) → scroll to **Your apps** → click
   the `</>` (web) icon → register an app (any nickname) → **do not** check
   "also set up Firebase Hosting" → it'll show you a `firebaseConfig` object
   that looks like:
   ```js
   const firebaseConfig = {
     apiKey: "AIza...",
     authDomain: "stay-in-touch-xxxxx.firebaseapp.com",
     projectId: "stay-in-touch-xxxxx",
     storageBucket: "stay-in-touch-xxxxx.firebasestorage.app",
     messagingSenderId: "...",
     appId: "1:...",
   };
   ```
5. Send me that object (paste it in chat) and I'll drop it into `index.html`
   in place of the `REPLACE_WITH_YOUR_...` placeholders, then commit and
   push — GitHub Pages will pick it up automatically.

Note: this app has no login screen (by design, per your call) — see the
comment at the top of `firestore.rules` for exactly what that trades away.

## Local preview

```bash
python -m http.server 5174
```
then open `http://localhost:5174`.

## Deploying changes

This is plain static files — commit and push to `main`, GitHub Pages
rebuilds automatically within a minute or two. Bump `CACHE_NAME` in `sw.js`
on any change so phones/browsers pick up the new version promptly instead of
serving a cached copy.
