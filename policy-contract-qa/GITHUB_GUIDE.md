# Publish the project to GitHub

1. Create a new empty repository on https://github.com (for example `policy-contract-qa`).
2. In the project root, check that `.env` and private PDFs are not present.
3. Open PowerShell in this folder and run:

```powershell
git init
git add .
git status
git commit -m "Build citation-grounded policy Q&A RAG app"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/policy-contract-qa.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

Before `git commit`, inspect `git status`. If `.env` appears, stop and remove it from staging; never publish API keys.
After pushing, copy the public repository URL into your project submission.
