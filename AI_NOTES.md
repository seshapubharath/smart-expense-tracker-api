# AI_NOTES.md

## AI Usage

AI (ChatGPT) was used primarily as a learning, explanation, and code review assistant throughout the assignment.

## 1. AI-generated vs. self-written code

### AI assistance

AI assisted with:

- Explaining FastAPI project structure.
- Explaining REST API concepts.
- Explaining FastAPI routing and request handling.
- Explaining Pydantic models and request validation.
- Explaining JSON file storage.
- Explaining pytest testing.
- Reviewing implementation and suggesting improvements.
- Helping troubleshoot import and testing issues.

### Written and assembled by me

The project implementation was manually created and integrated, including:

- Project folder structure.
- FastAPI application setup.
- Expense model.
- JSON storage implementation.
- API endpoints.
- pytest test cases.
- README documentation.
- Git repository setup.

Although AI provided guidance and example implementations, I manually integrated, modified, and tested the code before using it.

---

## 2. Validation and changes made

All generated suggestions were reviewed before being added to the project.

During development I:

- Verified every endpoint using FastAPI Swagger UI.
- Wrote and executed automated pytest tests.
- Fixed routing issues after testing.
- Corrected import path issues.
- Added duplicate ID validation.
- Added proper HTTP error handling using HTTPException.
- Verified all API endpoints after every major change.

The final project was tested successfully using:

```bash
python -m pytest -v
```

All tests passed before submission.

---

## 3. AI suggestions that were not used

Several suggestions were intentionally not included:

- Automatic ID generation was not implemented because the assignment specification explicitly includes `id` as part of the expense model.
- Docker support was not added because it was an optional bonus feature and the core assignment was completed first.
- Database integration (SQLite/PostgreSQL) was not added because the assignment specifically stated that in-memory or JSON file storage was acceptable.
- Some suggested code refactoring was intentionally kept simpler to improve readability for reviewers.

## Summary

AI was used as a development assistant for learning, explanation, debugging, and reviewing code. Final implementation decisions, testing, debugging, and verification were performed manually before submission.