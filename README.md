# RAG Pipeline

## Problem Statement
TO create a RAG end to end pipeline for a travel agency where the users can ask quriyes from the website using simple rag chatbot as it is difficult for the users to navigate all around the websites we build the rag instead of normal chatbot as normal chatbot fails for complex quieys and it starts hallucination which can be avoided by rag

## High Lvel Architecture

                User Query
                    ↓
                Query Embedding
                    ↓
                Vector Database Similarity Search
                    ↓
                Relevant Chunks Retrieved
                    ↓
                Prompt Construction (Context + Question)
                    ↓
                LLM Generates Answer

                
## Data Ingestion
-> public Website Pages of the tavel agency
-> Instagram Captoins and comments
-> Meatadata
-> chunking requirements

## Limit
we will only scrap data from public pages and public instagram profiles legally

## Ethical Note

This RAG system is designed to provide helpful travel information to users while respecting privacy and legal boundaries. We commit to:

- Scraping only publicly available data from official website pages and public social media profiles
- Respecting robots.txt and terms of service of all data sources
- Not collecting personal information or private user data
- Using data solely for improving travel recommendations and customer support
- Complying with data protection regulations (GDPR, CCPA, etc.)
- Transparently disclosing when responses are generated from retrieved public sources
- Regularly auditing data sources for accuracy and relevance



