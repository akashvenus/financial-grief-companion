# Financial Grief Companion — Frontend

React + TypeScript + Tailwind frontend for the Financial Grief Companion.
Built for a demo showcasing two AI-powered use cases for Canadians in financial crisis.

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| React 18 | UI framework |
| TypeScript | Type safety |
| Tailwind CSS | Styling |
| Vite | Dev server + bundler |
| React Router v6 | Client-side routing |

---

## Prerequisites

- Node.js 18+
- npm 9+
- Backend running on `http://localhost:5000` (see backend README)

---

## Setup

```bash
# 1. Install dependencies
npm install

# 2. Start the dev server
npm run dev
```

Open `http://localhost:5173` in your browser.

---

## How It Connects to the Backend

The `vite.config.ts` proxies all `/api` requests to the backend:

```ts
proxy: {
  '/api': {
    target: 'http://localhost:5000',
    changeOrigin: true,
  }
}
```

This means you never need to hardcode backend URLs or worry about CORS during development. Just make sure the backend is running before starting the frontend.

---

## Folder Structure

```
src/
├── main.tsx                  ← App entry point
├── App.tsx                   ← Router setup
├── index.css                 ← Global styles + Tailwind
├── lib/
│   ├── types.ts              ← All TypeScript interfaces
│   └── api.ts                ← All fetch calls to the backend
├── components/
│   ├── Nav.tsx               ← Top navigation bar
│   ├── PersonaSelector.tsx   ← Demo profile picker
│   ├── UrgencyCard.tsx       ← Colour-coded urgency item card
│   └── Spinner.tsx           ← Loading state component
└── pages/
    ├── TriagePage.tsx        ← Use Case 1: Financial Triage
    └── DocumentsPage.tsx     ← Use Case 2: Document Drafting
```

---

## Use Cases

### Use Case 1 — Financial Triage (`/triage`)
Select a demo profile and the AI classifies every debt and legal notice by urgency:
- **CRITICAL** — action needed within 7 days (eviction, utility shutoff, garnishment)
- **HIGH** — action needed within 30 days (collections letter, mortgage arrears)
- **MEDIUM** — action needed within 90 days (overdue accounts, credit impact)

Predatory loans are flagged separately using Canada's 35% criminal interest rate threshold.

### Use Case 2 — Document Drafting (`/documents`)
Select a profile, a debt, and a letter type:
- **Hardship Letter** — requests payment arrangement or forbearance from the creditor
- **Debt Verification Letter** — demands proof of debt under provincial collection law

All letters are generated with real Canadian legal references (CDSSA, BPCPA, FTA, CPA) and can be copied directly from the UI.

---

## Demo Profiles

| Profile | Province | Crisis |
|---------|----------|--------|
| Maria Santos | Ontario | Divorce |
| James Okafor | Alberta | Job Loss |
| Priya Nair | British Columbia | Business Collapse |

---

## Available Scripts

```bash
npm run dev        # Start dev server on localhost:5173
npm run build      # Build for production
npm run preview    # Preview production build locally
```

---

## Running Both Together

| Terminal | Directory | Command | URL |
|----------|-----------|---------|-----|
| 1 | `fgc-backend/` | `uvicorn app:app --port 5000 --reload` | localhost:5000 |
| 2 | `fgc-frontend/` | `npm run dev` | localhost:5173 |

Always start the backend first. The frontend loads but shows errors if the backend is not running.