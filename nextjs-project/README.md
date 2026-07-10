# AvaCare Next.js Frontend

Next.js wrapper for the AvaCare single-page prototype UI. The original HTML/CSS/JS prototype is integrated via `pages/index.js` using `dangerouslySetInnerHTML`, with application scripts injected on mount.

## Views

- **Landing** — hero, agent overview, feature cards
- **Apply** — membership application form
- **Login** — member access code sign-in
- **User Dashboard** — agents, calls, transcripts
- **Admin Console** — applications, users, routing, integrations, go-live checklist

## Demo Access

- **Member login:** access code `AC-4821`
- **Admin login:** tap the AvaCare logo 5 times on the landing page

## Development

```bash
cd nextjs-project
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000).

## Project Structure

```
nextjs-project/
├── lib/avacare-content.js   # HTML, CSS, and JS from the prototype
├── pages/
│   ├── _app.js
│   └── index.js             # dangerouslySetInnerHTML integration
├── package.json
└── next.config.js
```

## Note on Original HTML

The user's original HTML upload was not available in the agent environment. This implementation recreates the prototype architecture (multi-view SPA, routing simulation, admin/user dashboards) based on the documented specification. To swap in the exact original HTML, replace the exports in `lib/avacare-content.js`.
