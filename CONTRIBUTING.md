# Contributing

The files in `chapters/` are the source of truth. Keep changes focused, source claims from primary documentation when they may drift, and regenerate the complete guide in the same change.

## Editing Workflow

1. Create a short-lived branch from `main`.
2. Edit the relevant chapter instead of the compiled file in `guide/`.
3. Keep examples runnable or clearly label them as fragments and identify dialect-specific SQL.
4. Run the build and validation commands below.
5. Commit the chapter source and regenerated guide together.
6. Open a Bitbucket pull request that explains the reason for the content change.

```bash
python tools/build_guide.py
python tools/validate_docs.py
python tools/build_guide.py --check
```

Use `python tools/validate_docs.py --external` when links were added or changed. External checks are deliberately not part of CI because documentation sites can rate-limit or temporarily reject automated requests.

## Chapter Contract

Every numbered technical chapter uses these top-level sections:

- What It Is and Why It Matters
- Core Concepts
- Hands-On Essentials
- Role-Specific Applications
- Common Pitfalls and Best Practices
- Go Deeper
- Practice Checklist

Add the previous/contents/next navigation block at the end. If a new chapter changes the order, update the lists in both scripts under `tools/`, the root table of contents, and adjacent navigation links.

## Pull-Request Checklist

- [ ] The content is technically correct and time-sensitive claims use current primary sources.
- [ ] Secrets, private URLs, customer data, and personal data are absent.
- [ ] Commands identify destructive or environment-specific behavior.
- [ ] Code fences and local links validate.
- [ ] The compiled guide is current.
- [ ] The diff contains no stale export or duplicate source document.
