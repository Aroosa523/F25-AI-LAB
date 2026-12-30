
# PEAS:
# Performance: Give correct help and find a valid route.
# Environment: University campus.
# Actuators: Display route and guidance message.
# Sensors: Student's text query.

# 1. Campus Support Graph

campus = {
    "Helpdesk": ["Admin Block", "Library"],
    "Admin Block": ["Helpdesk", "Registration Office", "Fee Office"],
    "Library": ["Helpdesk", "IT Department"],
    "Registration Office": ["Admin Block"],
    "Fee Office": ["Admin Block"],
    "IT Department": ["Library"]
}


# 2. BFS Search Algorithm

def bfs(start, goal):

    queue = [[start]]
    visited = []

    while queue:

        path = queue.pop(0)
        location = path[-1]

        if location == goal:
            return path

        if location not in visited:
            visited.append(location)

            for place in campus[location]:
                if place not in visited:
                    new_path = path + [place]
                    queue.append(new_path)

    return None


# 3. Text Cleaning and Tokenization

def clean_text(query):
    
    query = query.lower()

    query = query.replace("?", "")
    query = query.replace(".", "")
    query = query.replace(",", "")
    query = query.replace("!", "")

    words = query.split()

    return words


# 4. Identify Student's Query

def identify_service(words):

    if "registration" in words or "admission" in words:
        return "Registration Office"

    elif "fee" in words or "payment" in words:
        return "Fee Office"

    elif "library" in words or "book" in words:
        return "Library"

    elif "computer" in words or "internet" in words:
        return "IT Department"

    else:
        return None


# 5. Main Helpdesk Assistant

def campus_helpdesk():

    print("\n===== CAMPUS HELPDESK ASSISTANT =====")
    print("Welcome! How can I help you?")
    
    query = input("\nEnter your question: ")

    words = clean_text(query)

    service = identify_service(words)

    if service is not None:

        route = bfs("Helpdesk", service)

        print("\nDetected Service:", service)

        print("Route:", " -> ".join(route))

        print("\nGuidance:")
        print("Please visit the", service,
            "for your required assistance.")

    else:

        print("\nSorry! I could not understand your query.")
        print("Please contact the campus Helpdesk for assistance.")


# Run Program

campus_helpdesk()
