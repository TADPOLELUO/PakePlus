import os
import google.generativeai as genai

def configure_gemini_api():
    """
    Configures the Gemini API with the key from environment variables.

    For this to work, you must set the GEMINI_API_KEY environment variable.
    For example, in your terminal:
    export GEMINI_API_KEY='YOUR_API_KEY_HERE'

    IMPORTANT: Do NOT hardcode your API key in this file.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable not set. Please set it to your Google Gemini API key.")
    genai.configure(api_key=api_key)

def generate_pet_profile_from_gemini(pet_info: dict) -> str:
    """
    Generates a creative pet profile using the Gemini API.

    Args:
        pet_info: A dictionary containing pet details like 'name', 'breed', 'age', and 'personality'.

    Returns:
        A string containing the generated pet profile.
    """
    try:
        configure_gemini_api()
        model = genai.GenerativeModel('gemini-pro')

        # Create a descriptive prompt for the AI
        prompt = (
            f"请为一只叫做'{pet_info.get('name', '我的宠物')}'的宠物生成一份生动有趣的个性档案。"
            f"它是一只{pet_info.get('age', '未知年龄')}的{pet_info.get('breed', '可爱')}。"
            f"它的性格特点是：{pet_info.get('personality', '活泼友好')}。"
            "请用优美的文笔，充满想象力地描述它的内心独白、性格分析，甚至可以给出一个有趣的职业倾向。"
            "请用中文回答。"
        )

        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        # In case of an API error, return a helpful message.
        print(f"An error occurred with the Gemini API: {e}")
        return f"无法生成宠物档案，发生错误：{e}"
