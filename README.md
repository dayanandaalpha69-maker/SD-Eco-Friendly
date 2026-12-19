# SD Eco-Friendly Enterprise

A mobile-first wholesale quote website for SD Eco-Friendly Enterprise, deployed with Streamlit and backed by Supabase.

## Features

- Wholesale quote request form
- 12-inch, 10-inch, 6-inch, and bowl calculator
- Automatic estimated totals
- Local logo and product images
- Supabase quote-inquiry storage
- Insert-only public database policy

## Project files

- `app.py` - Streamlit entry point
- `index.html` - Website UI and quote/calculator behavior
- `requirements.txt` - Python dependencies
- `logo.jpg`, `banner.jpg`, `plates.jpeg`, `bowls.jpeg` - Local image assets
- `supabase/migrations/001_create_quote_inquiries.sql` - Creates the quote table and public insert policy
- `supabase/migrations/002_add_estimated_total.sql` - Adds the estimated total column to existing deployments

## Run locally

1. Install Python dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

2. Create `.streamlit/secrets.toml`:

   ```toml
   [supabase]
   project_url = "https://your-project.supabase.co"
   anon_key = "your-supabase-anon-public-key"
   ```

3. Start the app:

   ```bash
   python -m streamlit run app.py
   ```

4. Open `http://localhost:8501`.

Never commit `.streamlit/secrets.toml` or a Supabase service-role/secret key. The local `.gitignore` excludes the secrets file.

## Supabase setup

Run `supabase/migrations/001_create_quote_inquiries.sql` in the Supabase Dashboard SQL Editor for a new database.

For an existing database created before `estimated_total` was added, run `supabase/migrations/002_add_estimated_total.sql`.

The table stores:

- Inquiry ID
- Company and buyer details
- Monthly volume
- Phone and optional email
- Selected SKUs
- Calculator size, quantity, and estimate
- Numeric `estimated_total`
- Creation timestamp

The public RLS policy allows anonymous and authenticated users to insert quote inquiries. It does not allow public reading or updating.

## Streamlit Community Cloud

1. Deploy repository `dayanandaalpha69-maker/SD-Eco-Friendly`.
2. Set the main file to `app.py`.
3. In app settings, open **Secrets** and add:

   ```toml
   [supabase]
   project_url = "https://your-project.supabase.co"
   anon_key = "your-supabase-anon-public-key"
   ```

4. Save the secrets and reboot the app.

## Live app

https://sdecofriendly.streamlit.app/