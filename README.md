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

Serve `senepol-media` as the website document root and configure extensionless routes to their matching HTML files. `serve.py` is a local preview server, not a production deployment service.

Local backups, logs and process files are excluded from Git.
