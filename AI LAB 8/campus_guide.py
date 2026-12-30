
# =====================================
# LAB 8: STUDENT CAMPUS GUIDE
# =====================================

import re
from collections import deque

# Campus Services Dictionary

services = {
    "library": {
        "keywords": ["library", "books", "reading"],
        "location": "Library",
        "response": "You can visit the university library for books and reading facilities."
    },

    "registration": {
        "keywords": ["registration", "admission", "enrollment"],
        "location": "Registration Office",
        "response": "Please visit the Registration Office for enrollment and registration help."
    },

    "fees": {
        "keywords": ["fees", "fee", "payment", "challan"],
        "location": "Fee Office",
        "response": "The Fee Office can help you with fee payments and challans."
    },

    "computer": {
        "keywords": ["computer", "lab", "laboratory"],
        "location": "Computer Lab",
        "response": "You can visit the Computer Lab for computer-related assistance."
    }
}

# Campus Graph

campus_graph = {
    "Helpdesk": ["Main Hall"],
    "Main Hall": ["Helpdesk", "Library", "Registration Office"],
    "Library": ["Main Hall", "Computer Lab"],
    "Registration Office": ["Main Hall", "Fee Office"],
    "Fee Office": ["Registration Office", "Computer Lab"],
    "Computer Lab": ["Library", "Fee Office"]
}

# NLP: Text Cleaning and Tokenization

def process_query(query):
    query = query.lower()
    query = re.sub(r'[^a-z0-9\s]', '', query)
    query = query.strip()
    tokens = query.split()
    return tokens

# Identify Campus Service

def identify_service(tokens):
    for service_name, details in services.items():
        for keyword in details["keywords"]:
            if keyword in tokens:
                return service_name
    return None

# BFS: Breadth First Search

def bfs(graph, start, goal):
    queue = deque([[start]])
    visited = set()

    while queue:
        path = queue.popleft()
        current = path[-1]

        if current == goal:
            return path

        if current not in visited:
            visited.add(current)

            for neighbor in graph[current]:
                if neighbor not in visited:
                    new_path = path + [neighbor]
                    queue.append(new_path)

    return None

# Main Student Campus Guide

def campus_guide():

    print("\n===== STUDENT CAMPUS GUIDE =====")
    print("Welcome! How can I help you?")

    query = input("\nEnter your question: ")

    tokens = process_query(query)
    service = identify_service(tokens)

    if service is None:
        print("\nSorry! I could not understand your query.")
        print("Please contact the campus Helpdesk for assistance.")
        return

    destination = services[service]["location"]
    response = services[service]["response"]

    route = bfs(campus_graph, "Helpdesk", destination)

    print("\n===== RESULT =====")
    print("Identified Service:", service.title())
    print("Response:", response)

    if route:
        print("Route:", " -> ".join(route))
    else:
        print("No route found.")

# Run Program

if __name__ == "__main__":
    campus_guide()
