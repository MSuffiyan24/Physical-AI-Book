# Quickstart: Verifying Course Polish

**Feature**: 012-course-polish

## Verification Steps

### 1. Build the Site
Ensure all links are valid and the build completes without errors.
```bash
npm run build
```

### 2. Content Audit
Check for remaining placeholders.
```bash
grep -r "TODO" docs/
grep -r "PLACEHOLDER" docs/
```

### 3. Word Count Check
Ensure advanced modules meet the content density requirements.
```bash
# Example for VLA overview
wc -w docs/vla/overview.md
```

### 4. Sidebar Check
View the sidebar in a local development server to verify learning flow.
```bash
npm run start
```
