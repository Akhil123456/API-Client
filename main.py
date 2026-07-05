import requests  # HTTP library for making HTTP requests

def get_random_joke():  # Define a function to fetch a random joke from the API
    url = "https://official-joke-api.appspot.com/random_joke"  
    response = requests.get(url)
    
    # Inspect the HTTP status code to determine if the request succeeded
    if response.status_code == 200:  # 200 means the request was successful
        joke_data = response.json()  # Parse the response body as JSON into a Python dict
        setup = joke_data.get("setup")  # Extract the 'setup' part of the joke from the JSON
        punchline = joke_data.get("punchline")  # Extract the 'punchline' part of the joke
        return f"{setup} - {punchline}"  # Combine setup and punchline and return the full joke string
    else:  # Non-200 HTTP responses
        return "Failed to retrieve a joke."  # Return an error string when the request did not succeed
    
if __name__ == "__main__":
    # Only run this block when the file is executed as a script
    print("\n===================")
    print("\n.    API Client    .")
    print("\n===================")
    # Call the function and print its returned joke string
    print(get_random_joke())