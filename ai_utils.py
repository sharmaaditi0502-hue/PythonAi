import openai

openai.api_key = 'YOUR_OPENAI_API_KEY'  # Replace with your actual API key

def get_task_suggestion(task_desc):
    prompt = f"Suggest improvements or next steps for this task: {task_desc}"
    response = openai.Completion.create(
        model="text-davinci-003",
        prompt=prompt,
        max_tokens=50
    )
    suggestion = response.choices[0].text.strip()
    return suggestion
