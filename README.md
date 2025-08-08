# Content Creator AI - LensAI

An intelligent AI-powered social media content generator specifically designed for photographers. Built with LangChain and OpenAI's GPT-4, this tool analyzes your photography website and creates engaging social media posts that match your brand voice and style.

## 🤖 About LensAI

LensAI is your digital photography business assistant that creates personalized social media content. It analyzes your website to understand your brand voice, examines specific photo albums, and generates engaging posts for Facebook and Instagram that perfectly match your photography style.

## ✨ Features

- **Brand Voice Analysis**: Automatically analyzes your photography website to understand your unique style and tone
- **Album-Specific Content**: Creates posts based on specific photo galleries or albums
- **Multi-Platform Support**: Generates content for both Facebook and Instagram with platform-optimized formats
- **Interactive Refinement**: Allows you to provide feedback and generate new versions until you're satisfied
- **Batch Processing**: Create multiple posts for different albums in one session
- **Smart Hashtag Integration**: Includes relevant and trending hashtags for better reach

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenAI API key
- Internet connection

### Installation

1. **Navigate to the project directory**
   ```bash
   cd content_creator
   ```

2. **Install required dependencies**
   ```bash
   pip install langchain-openai langchain-core python-dotenv
   ```

3. **Set up your environment variables**
   
   Create a `.env` file in the project directory:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

### Usage

1. **Run the content creator**
   ```bash
   python content_creator.py
   ```

2. **Enter your website URL** when prompted
   - This should be your main photography website
   - LensAI will analyze this to understand your brand voice

3. **Enter the album URL** when prompted
   - This should be a specific photo gallery or album you want to post about
   - LensAI will analyze the content to create relevant posts

4. **Review the generated drafts**
   - Facebook post with 3-5 relevant hashtags
   - Instagram caption with 7-10 trending hashtags

5. **Provide feedback or approve**
   - Type `looks good` to approve the content
   - Or provide a new idea to generate a different post

6. **Create more posts** (optional)
   - Choose to create posts for other albums
   - Start the process again with new URLs

## 📊 How It Works

### Stage 1: Brand Voice Analysis
LensAI analyzes your main photography website to extract:
- Primary photography style (wedding, portrait, landscape, etc.)
- Overall tone and feeling (romantic, modern, adventurous, etc.)
- Brand voice and style guide

### Stage 2: Album Analysis
LensAI examines the specific album URL to understand:
- Visual details and mood of the photos
- Story and context of the gallery
- Key moments and highlights

### Stage 3: Content Generation
Using both analyses, LensAI creates:
- **Facebook Post**: Story-focused content with 3-5 hashtags
- **Instagram Caption**: Visually-focused content with 7-10 hashtags

### Stage 4: Interactive Refinement
- Review the generated drafts
- Provide feedback or new ideas
- Generate new versions until satisfied
- Approve when ready

## 💬 Interactive Features

### Feedback Loop
- **"looks good"**: Approves the current drafts
- **New idea**: Generates a completely new post based on your input
- **Multiple iterations**: Keep refining until you're satisfied

### Batch Processing
- Create posts for multiple albums in one session
- Start over with new URLs for different galleries
- Maintain consistent brand voice across all posts

## 🛠️ Technical Details

### Architecture
- **LangChain Framework**: Powers the AI content generation pipeline
- **OpenAI GPT-4**: Provides intelligent content creation and analysis
- **Web Scraping**: Uses WebBaseLoader to extract website and album content
- **Multi-Stage Processing**: Brand analysis → Album analysis → Content generation → Refinement

### Key Components

1. **Brand Voice Analysis**: `get_brand_voice()` function
2. **Album Analysis**: `get_album_details()` function
3. **Content Generation**: `generate_social_posts()` function
4. **Interactive Refinement**: `refine_draft_with_new_idea()` function
5. **Main Loop**: `run_lens_ai()` function

### Content Processing
- Limits content to 8,000 characters for optimal performance
- Processes both website and album content
- Maintains brand consistency across all generated content

## 📝 Example Usage

```
Welcome to LensAI! Please enter your main photography website URL: https://example-photography.com
Now, please enter the URL of the specific album or gallery you want to post about: https://example-photography.com/wedding-gallery

🔎 Stage 1: Analyzing https://example-photography.com to understand your brand voice...
✅ Brand Voice & Style Guide created successfully.

📸 Stage 2: Analyzing the specific album at https://example-photography.com/wedding-gallery...
✅ Album details extracted.

✍️ Stage 3: Drafting social media posts...
✅ Facebook and Instagram drafts are ready for review.

--- DRAFTS FOR YOUR REVIEW ---

--- Facebook Draft ---
Just delivered this beautiful rustic wedding gallery! Sarah and Tom's special day was filled with love, laughter, and those perfect golden hour moments. Every detail captured their unique story - from the emotional first dance to the fun candid shots of guests celebrating. These are the moments that make my job so rewarding! 📸💕 #weddingphotography #rusticwedding #goldenhour #weddingphotographer #love

--- Instagram Draft ---
✨ When love meets golden hour magic ✨

Sarah and Tom's rustic wedding was everything dreams are made of. From the emotional first dance to the laughter-filled reception, every moment was pure joy to capture. These are the stories that make my heart sing! 📸

What's your favorite wedding moment to photograph? Share below! 👇

#weddingphotography #rusticwedding #goldenhour #weddingphotographer #love #wedding #photography #bride #groom #weddingday #weddinginspiration #photographer #weddingphotos #weddingphotography #rustic #goldenhourphotography
------------------------------

What do you think? (Type a new idea, or 'looks good' to approve): looks good

✨ Great! Your content is approved and ready to be published.

Would you like to create another post for a different album? (yes/no): no

Thank you for using LensAI. Goodbye! 👋
```

## 🔧 Customization

### Modifying Brand Analysis
To change how LensAI analyzes your brand voice, modify the `analysis_prompt_template` in the `get_brand_voice()` function:

```python
analysis_prompt_template = """
You are LensAI, an expert social media strategist specializing in the photography industry. 
Your task is to perform a deep analysis of the following website content: {website_content}.

Extract the core brand identity, including:
1. The primary photography style (e.g., wedding, portrait, landscape).
2. The overall tone and feeling (e.g., romantic, modern, adventurous).
3. [Add your custom analysis criteria here]

Synthesize this into a concise 'Brand Voice & Style Guide' document.
"""
```

### Adjusting Content Style
To modify the content generation style, update the prompt templates in `generate_social_posts()`:

```python
fb_prompt_template = """
Acting as LensAI, use the provided 'Brand Voice & Style Guide' and the specific 'Album Details' to create an engaging Facebook post. [Your custom instructions here]

**Brand Voice & Style Guide:**
{brand_voice_document}

**Specific Album Details:**
{album_details}

Now, create a new, original Facebook post draft.
"""
```

## 🚨 Troubleshooting

### Common Issues

1. **"OpenAI API key not found"**
   - Ensure your `.env` file exists and contains the correct API key
   - Verify the API key is valid and has sufficient credits

2. **"Could not load the main website"**
   - Check if the URL is accessible
   - Ensure the website doesn't block web scraping
   - Try a different URL

3. **"Could not load the album URL"**
   - Verify the album URL is correct
   - Ensure the gallery is publicly accessible
   - Try a different album URL

4. **Import errors**
   - Run `pip install -r requirements.txt` to install all dependencies
   - Ensure you're using Python 3.8 or higher

### Performance Tips

- The tool processes up to 8,000 characters of website/album content
- For large websites, the most important content is prioritized
- Consider the analysis time for complex websites with many pages

## 📈 Best Practices

### For Optimal Results

1. **Use Your Main Website**: Provide your primary photography website URL for accurate brand analysis
2. **Specific Album URLs**: Use direct links to specific galleries for better content relevance
3. **Clear Feedback**: When providing feedback, be specific about what you want to change
4. **Consistent Branding**: Use the same main website URL for multiple posts to maintain brand consistency

### Content Strategy

- **Facebook**: Focus on storytelling and community engagement
- **Instagram**: Emphasize visual appeal and trending hashtags
- **Hashtags**: Use a mix of popular and niche hashtags for better reach
- **Frequency**: Create posts for different albums to maintain consistent social media presence

## 🤝 Contributing

Feel free to contribute to this project by:
- Reporting bugs
- Suggesting new features
- Improving documentation
- Adding new social media platforms
- Enhancing the brand analysis capabilities

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Built with [LangChain](https://langchain.com/)
- Powered by [OpenAI GPT-4](https://openai.com/)
- Inspired by the need for photographers to create engaging social media content efficiently

---

**Note**: This tool is designed for educational and professional use. Always respect website terms of service and robots.txt when analyzing websites. The generated content should be reviewed and approved before publishing to ensure it aligns with your brand guidelines. 