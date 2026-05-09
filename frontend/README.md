# Surgical Data Platform Frontend

This repository contains the Vue.js frontend for the Surgical Data Platform. It communicates with the backend API to display real‑time instrument data, list surgery sessions, and handle user authentication.

## Project Structure

```
frontend/
├─ components/
│  ├─ SurgicalInstrumentDashboard.vue
│  ├─ SurgerySessionList.vue
│  └─ UserAuthentication.vue
├─ services/
│  └─ api.js
├─ App.vue
├─ main.js
├─ package.json
└─ README.md
```

## Setup

```bash
# Install dependencies
npm install

# Run development server
npm run dev
```

The app will be available at `http://localhost:5173`.

## Build

```bash
npm run build
```

## Notes

- The backend API is assumed to be running at `http://localhost:8000/api`.
- JWT tokens are stored in `localStorage` and attached to every request.
- The dashboard refreshes instrument data every 5 seconds.

---

Happy coding!
