const { GoogleGenerativeAI } = require('@google/generative-ai');

class AIService {
  constructor() {
    const apiKey = process.env.GEMINI_API_KEY;
    
    if (!apiKey) {
      console.warn('⚠️ GEMINI_API_KEY not set. AI features will be limited.');
      this.genAI = null;
    } else {
      this.genAI = new GoogleGenerativeAI(apiKey);
      this.model = this.genAI.getGenerativeModel({ model: 'gemini-pro' });
      console.log('🤖 Gemini AI initialized');
    }
  }

  async analyzeIoTData(topic, data) {
    if (!this.genAI) {
      return {
        summary: 'AI analysis unavailable (API key not configured)',
        insights: [],
        recommendations: [],
        anomalies: []
      };
    }

    try {
      const dataString = typeof data === 'string' ? data : JSON.stringify(data, null, 2);
      
      const prompt = `Analyze the following IoT sensor data from topic "${topic}":

Data:
${dataString}

Please provide:
1. A brief summary of the data
2. Key insights or patterns
3. Any anomalies or unusual values detected
4. Recommendations for action or optimization

Format your response as JSON with the following structure:
{
  "summary": "brief summary",
  "insights": ["insight 1", "insight 2"],
  "anomalies": ["anomaly 1", "anomaly 2"],
  "recommendations": ["recommendation 1", "recommendation 2"]
}`;

      const result = await this.model.generateContent(prompt);
      const response = await result.response;
      const text = response.text();
      
      // Try to parse JSON response
      try {
        // Extract JSON from markdown code blocks if present
        const jsonMatch = text.match(/```json\n([\s\S]*?)\n```/) || text.match(/```\n([\s\S]*?)\n```/);
        const jsonText = jsonMatch ? jsonMatch[1] : text;
        return JSON.parse(jsonText);
      } catch (parseError) {
        // If parsing fails, return structured format with raw text
        return {
          summary: text.substring(0, 200),
          insights: [text],
          anomalies: [],
          recommendations: []
        };
      }
    } catch (error) {
      console.error('AI Analysis Error:', error);
      return {
        summary: 'Error analyzing data',
        insights: [],
        anomalies: [],
        recommendations: [],
        error: error.message
      };
    }
  }

  async generateReport(dataPoints) {
    if (!this.genAI) {
      return 'AI reporting unavailable (API key not configured)';
    }

    try {
      const prompt = `Generate a comprehensive ERP report based on the following IoT data points:

${JSON.stringify(dataPoints, null, 2)}

Please provide:
1. Executive Summary
2. Trends Analysis
3. Performance Metrics
4. Action Items
5. Forecasts and Predictions`;

      const result = await this.model.generateContent(prompt);
      const response = await result.response;
      return response.text();
    } catch (error) {
      console.error('Report Generation Error:', error);
      return 'Error generating report: ' + error.message;
    }
  }

  async queryData(question, context) {
    if (!this.genAI) {
      return 'AI query unavailable (API key not configured)';
    }

    try {
      const prompt = `Based on the following ERP IoT data context:

${JSON.stringify(context, null, 2)}

Answer this question: ${question}

Provide a clear, concise, and actionable answer.`;

      const result = await this.model.generateContent(prompt);
      const response = await result.response;
      return response.text();
    } catch (error) {
      console.error('Query Error:', error);
      return 'Error processing query: ' + error.message;
    }
  }
}

module.exports = new AIService();

