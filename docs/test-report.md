# StorePro AI - Test Report

## 1. Testing Environment

- Backend: Python, FastAPI
- Frontend: HTML, CSS, JavaScript, Bootstrap 5
- Data processing: Pandas, NumPy
- Recommendation algorithm: Scikit-learn
- Database: CSV datasets

## 2. Backend Tests

| Test | Expected Result | Observed Status |
|---|---|---|
| API root endpoint | API returns running status | Passed |
| API documentation | Swagger UI loads | Passed |
| Product listing | Product records returned | Passed |
| Product recommendations | Relevant products returned | Tested previously |
| Sales summary | Sales statistics returned | Passed |
| Top-selling products | Ranked products returned | Endpoint available |

## 3. Frontend Tests

| Test | Expected Result | Observed Status |
|---|---|---|
| Frontend initialization | Application loads | Passed |
| Product loading | Products displayed | Passed |
| Dashboard statistics | Statistics loaded | Passed |
| API connection | Frontend communicates with backend | Passed |

## 4. Recommendation Evaluation

The recommendation engine uses TF-IDF vectorization and cosine similarity to identify products related to customer queries.

Evaluation questions are available in:

`eval/chat_questions.csv`

## 5. Known Limitations

- Recommendations depend on product descriptions, categories, tags, and other available text.
- The recommendation engine is not a large language model.
- Price filtering, product comparison, and conversational explanations require separate functionality if they are not implemented in the current application.

## 6. Overall Result

The original FastAPI backend and Bootstrap frontend have been started and tested successfully. Further testing is recommended before final submission, particularly for individual recommendation queries, image loading, and edge cases.
