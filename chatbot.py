"""
Addiction Data Chatbot Core Module
Handles data queries and Gemini API integration
"""

import pandas as pd
import google.generativeai as genai
from typing import Optional, Tuple
import os
from dotenv import load_dotenv

load_dotenv()

class AddictionChatbot:
    def __init__(self, csv_path: str, api_key: Optional[str] = None):
        """
        Initialize the chatbot with data and Gemini API.

        Args:
            csv_path: Path to the CSV data file
            api_key: Google Gemini API key (optional, can be set via .env or parameter)
        """
        # Load dataset
        self.df = pd.read_csv(csv_path)
        self.df.columns = self.df.columns.str.lower()

        # Initialize Gemini API
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        if self.api_key:
            genai.configure(api_key=self.api_key)
            self.model = genai.GenerativeModel('gemini-2.5-flash-lite')
        else:
            self.model = None

    def search_data(self, query: str) -> pd.DataFrame:
        """
        Search the dataset for relevant records based on query keywords.

        Args:
            query: User's search query

        Returns:
            DataFrame with matching records
        """
        query_lower = query.lower()
        keywords = query_lower.split()

        # Search across relevant columns
        mask = pd.Series([False] * len(self.df))

        for keyword in keywords:
            mask |= (
                self.df['name'].str.contains(keyword, case=False, na=False) |
                self.df['country'].str.contains(keyword, case=False, na=False) |
                self.df['city'].str.contains(keyword, case=False, na=False) |
                self.df['gender'].str.contains(keyword, case=False, na=False) |
                self.df['employment_status'].str.contains(keyword, case=False, na=False) |
                self.df['mental_health_status'].str.contains(keyword, case=False, na=False)
            )

        return self.df[mask]

    def get_statistics(self, filters: dict = None) -> dict:
        """
        Generate statistics from the dataset.

        Args:
            filters: Optional dictionary of column:value pairs to filter data

        Returns:
            Dictionary of statistics
        """
        data = self.df.copy()

        # Apply filters if provided
        if filters:
            for col, val in filters.items():
                if col in data.columns:
                    data = data[data[col].astype(str).str.contains(str(val), case=False, na=False)]

        stats = {
            'total_records': len(data),
            'average_age': data['age'].mean(),
            'average_bmi': data['bmi'].mean(),
            'average_smokes_per_day': data['smokes_per_day'].mean(),
            'average_drinks_per_week': data['drinks_per_week'].mean(),
            'gender_distribution': data['gender'].value_counts().to_dict(),
            'employment_distribution': data['employment_status'].value_counts().to_dict(),
            'mental_health_distribution': data['mental_health_status'].value_counts().to_dict(),
        }

        return stats

    def generate_response(self, query: str, data_context: str = "") -> str:
        """
        Generate a response using Gemini API with data context.

        Args:
            query: User's question
            data_context: Context from the dataset

        Returns:
            Generated response string
        """
        if not self.model:
            return "API key not configured. Please add GOOGLE_API_KEY to .env file."

        prompt = f"""You are a helpful chatbot assistant specializing in addiction and health data analysis.

User Question: {query}

Data Context (if available):
{data_context if data_context else "No specific data found in the dataset."}

Please provide a helpful, accurate response. Be empathetic when discussing addiction-related topics.
Keep your response concise and informative."""

        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error generating response: {str(e)}"

    def process_question(self, question: str) -> Tuple[str, Optional[pd.DataFrame], str]:
        """
        Process a user question and generate a response.

        Args:
            question: User's question

        Returns:
            Tuple of (response, relevant_data, source)
        """
        # Search for relevant data
        results = self.search_data(question)

        # Prepare context
        if len(results) > 0:
            context = f"Found {len(results)} relevant records in the dataset.\n"

            # Get statistics from results
            stats = self.get_statistics()
            context += f"\nDataset Statistics:\n"
            context += f"- Total Records: {stats['total_records']}\n"
            context += f"- Average Age: {stats['average_age']:.1f}\n"
            context += f"- Average BMI: {stats['average_bmi']:.1f}\n"
            context += f"- Average Daily Cigarettes: {stats['average_smokes_per_day']:.1f}\n"
            context += f"- Average Weekly Drinks: {stats['average_drinks_per_week']:.1f}\n"

            source = "Dataset + AI Insights"
        else:
            context = "No specific records found in the dataset. Providing general information."
            source = "AI Generated"
            results = None

        # Generate response
        response = self.generate_response(question, context)

        return response, results, source
