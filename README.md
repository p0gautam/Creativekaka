# Creative Kaka

Website project for **creativekaka.com**.

## Local preview

Requires Python 3. From the repository root, run:

```sh
python serve.py
```

Open http://localhost:3001. The preview server supports clean URLs such as `/travel`, `/real-estate`, `/media-production` and `/about`. Set `CREATIVE_KAKA_PORT` to use another port.

## Project layout

- `senepol-media/`: current website pages, shared styles, JavaScript and image assets. The directory retains its original name.
- `backend/schema.sql`: Supabase enquiry database schema.
- `backend/submit-enquiry.ts`: enquiry Edge Function source; server secrets come from Supabase environment variables.
- `serve.py`: local preview server.
- Root Python scripts: historical editing utilities; rerunning them may overwrite current website content.

## Backend status

Supabase project: `creativekaka` (`cksuaxijtroccbknvimp`). The four website enquiry forms submit to the `submit-enquiry` Edge Function. Success is displayed only after the backend confirms storage. WhatsApp remains optional. The private `enquiries` table is accessible to authorised administrators in the Supabase dashboard; public database reads and writes are denied. Requests are validated and limited to five per network address per ten minutes. Retries reuse a UUID to avoid duplicate records.

Only a publishable application key is present in source. Never commit service-role keys or environment files.

## Hosting

### Git-based static deployment

For Hostinger's **Node.js** import flow, use preset **Other**, Node **24.x**, repository root `./`, build command `npm run build`, package manager `npm`, output directory `dist`, and entry file `server.mjs`. The entry file exists both at repository root and in the build output. `npm start` runs the server and respects the hosting-provided `PORT`. No environment secrets are needed on this host. Run `npm run test:hosting` after building to verify routes and private-file protection.

- Framework / preset: **Static / Other**
- Node version: **20 or newer**
- Build command: `npm run build`
- Publish / output directory: `dist`
- Repository root: `/`

The build needs no third-party packages. It includes directory indexes for clean URLs and `/admin/`. Publish only `dist`, never the repository root: private local credentials and backend source are not website assets. The Supabase backend is already hosted separately.

Serve `senepol-media` as the website document root and configure extensionless routes to their matching HTML files. `serve.py` is a local preview server, not a production deployment service.

Local backups, logs and process files are excluded from Git.

## Private enquiry dashboard

Open `/admin/` to sign in. Approved accounts are `raj@creativekaka.com` and `prasoon@creativekaka.com`. Passwords are provided separately in the local `.env.admin-credentials` file, excluded from Git and outside the public document root. These usernames do not provision email inboxes.

The dashboard uses Supabase Auth and a database-managed `dashboard_admins` allowlist. RLS permits enquiry reads only for listed user IDs. Administrators have no enquiry write/delete permission. Do not grant allowlist write access to authenticated clients. Access tokens stay in memory; reloading or an expired session requires signing in again.

Enquiries are newest-first with category filters, search, expandable details and automatic refresh every minute while the page is visible. Categories include Travel, Real Estate, Media Production, Clinics and General; additional business types appear automatically.

Deployment: serve the `senepol-media` directory. `/admin/` must resolve to `admin/index.html`; the local preview handles this automatically. No private credentials are needed by the static hosting provider.

Auth advisor note: Supabase reports leaked-password protection as disabled. The generated account passwords are unique random values. Project owners can enable the additional check in Auth settings: https://supabase.com/docs/guides/auth/password-security#password-strength-and-leaked-password-protection
