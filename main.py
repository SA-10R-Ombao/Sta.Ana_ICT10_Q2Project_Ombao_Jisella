from pyscript import display, document

# Define club information using dictionaries
club_info = {
            "Glee": {
                "name": "Glee Club 🎵",
                "description": "For sharing the gift of music and blending the harmonies of one another.",
                "meeting_time": "Every Wednesday and Thursday 3:30-4:30 PM",
                "location": "Music Room",
                "advisor": "Ms. Llana",
                "members": 30,
                "category": "Arts"
            },
            "Karate": {
                "name": "Karate Club 🥋",
                "description": "Take part in learning how to defend yourself and learning te art of discipline.",
                "meeting_time": "Every Monday to Thursday 4:00-6:00 PM",
                "location": "East Gymnasium",
                "advisor": "Mr. Vario",
                "members": 25,
                "category": "Academic"
            },
            "Dance": {
                "name": "Dance Club 💃",
                "description": "Let the rhytm of your body shine with the art of dance.",
                "meeting_time": "Every Tuesday and Friday 3:30-4:30 PM",
                "location": "Music Room",
                "advisor": "Mr. Sumong",
                "members": 12,
                "category": "Arts"
            },
            "Speaking": {
                "name": "Speaking Club 📣",
                "description": "Develop public speaking and confidence here",
                "meeting_time": "Every Monday 3:30-5:00 PM",
                "location": "Room 318",
                "advisor": "Ms. Auzure",
                "members": 10,
                "category": "Academic"
            },
            "Journalist": {
                "name": "Journalist Club ✍️",
                "description": "Write, research, explore! Make it worthwhile spreading the news.",
                "meeting_time": "Every Thursday 2:30-4:00 PM",
                "location": "Room 101",
                "advisor": "Ms. Inaya",
                "members": 20,
                "category": "Arts"
            },
            "": {
                "name": "",
                "description": "",
                "meeting_time": "",
                "location": "",
                "advisor": "",
                "members": "",
                "category": ""
            }
        }
        
def show_club_info(e):
    document.getElementById('club-info').innerHTML = " "
    selected_club = document.getElementById("club-select").value
    info = club_info.get(selected_club, club_info[""])
            
    output = f"""
            {info['name']}
            Description:{info['description']}
            Meeting Time: {info['meeting_time']}
            Location: {info['location']}
            Advisor: {info['advisor']}
            Number of Members: {info['members']}
            Category: {info['category']}
            """
    display(output, target="club-info")