# StorePro AI — Data and Prompt Documentation

## 1. Product Dataset

File: `data/products.csv`

The product dataset contains the following fields:

| Column | Description |
|---|---|
| product_id | Unique product identifier |
| name | Product name |
| category | Product category |
| price | Product price |
| stock_qty | Available stock quantity |
| color | Product color |
| tags | Product keywords and tags |
| description | Product description |

## 2. Sales Dataset

File: `data/sales.csv`

| Column | Description |
|---|---|
| date | Sales transaction date |
| product_id | Related product identifier |
| units_sold | Number of units sold |

## 3. Data Preprocessing

The product text fields are combined into one text representation using:

- Product name
- Category
- Color
- Tags
- Description

Missing text values are replaced with empty strings.

## 4. AI Recommendation Method

StorePro AI uses:

- TF-IDF (Term Frequency–Inverse Document Frequency)
- Cosine Similarity
- Text-based product matching

The recommendation engine converts product descriptions into numerical vectors and compares them with customer search queries.

## 5. Example Customer Prompts

1. Recommend comfortable running shoes for sports.
2. Find a laptop for university students.
3. Show wireless headphones.
4. Suggest a cheaper alternative.
5. Recommend products for everyday use.
6. Find products in a particular category.

## 6. Recommendation Output

The recommendation engine returns:

- Product ID
- Product name
- Category
- Price
- Stock quantity
- Similarity score

## 7. Limitations

The recommendation engine is based on product text similarity. It does not independently understand customer intent like a large language model, and its results depend on the quality of the product descriptions and tags.
