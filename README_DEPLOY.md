Deployment instructions — Streamlit app (Tree++ Actions)

This repo contains:
- `streamlit_app.py` — interactive UI wireframe for Tree++ Actions
- `Tree_Actions_Wireframe.html` — static wireframe
- `Tree_Actions_Presentation.md` / `.pptx` — presentation files

Requirements
```
streamlit
```

Note: `@marp-team/marp-cli` is a Node.js tool, not a Python package. To build the Marp presentation or generate PPTX files, install/run via npm or npx:

```bash
# install globally
npm install -g @marp-team/marp-cli

# or use npx (no install required):
npx @marp-team/marp-cli Tree_Actions_Presentation.md --html -o Tree_Actions_Presentation.html

# For editable PPTX (experimental, requires LibreOffice):
npx @marp-team/marp-cli Tree_Actions_Presentation.md --pptx --pptx-editable -o Tree_Actions_Presentation.pptx
```

Option A — Deploy to Hugging Face Spaces (recommended)
1. Create a GitHub repo or use an existing one and push this project.
2. In Hugging Face, create a new Space, choose `Streamlit` as SDK, connect your GitHub repo or import from the repo URL.
3. Ensure `requirements.txt` is present at repo root. Spaces will install dependencies automatically.
4. After creation, the Space will build and serve your Streamlit app at `https://<your-space>.hf.space`.

Quick commands to push (replace placeholders):
```bash
git remote add origin git@github.com:<user>/<repo>.git
git branch -M main
git add .
git commit -m "Initial: Tree++ Actions Streamlit app"
git push -u origin main
```

Option B — Streamlit Community Cloud
1. Push the project to GitHub.
2. Go to https://share.streamlit.io and sign in with your GitHub account.
3. Click "New app" → pick the repo and branch, and set the file path to `streamlit_app.py`.
4. Set any secrets/env if needed. The app will be live at `https://share.streamlit.io/<user>/<repo>/<branch>`.

Option C — Programmatic Hugging Face Space creation
- If you provide a Hugging Face token, we can create a Space programmatically using the `huggingface_hub` CLI or the web API and push the repo. (Requires token with `repo` scope.)

Notes
- Hugging Face Spaces is recommended for easy sharing and persistent public URL.
- Streamlit Community Cloud is an easy alternative but requires GitHub sign-in.
- For private deployment, use Render/Heroku/Cloud Run — they require additional config.

If you want, I can:
- Initialize a local git repo and commit (done next).
- Help create a GitHub repo (requires your credentials/token).
- Programmatically create a HF Space if you provide an HF token.
