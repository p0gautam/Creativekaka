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

Supabase project: `creativekaka` (`cksuaxijtroccbknvimp`). Backend source is included, but the current frontend form handler has not yet been connected to the Supabase endpoint. Do not treat WhatsApp enquiry preparation as a saved database submission.

Only a publishable application key is present in source. Never commit service-role keys or environment files.

## Hosting

Serve `senepol-media` as the website document root and configure extensionless routes to their matching HTML files. `serve.py` is a local preview server, not a production deployment service.

Local backups, logs and process files are excluded from Git.
