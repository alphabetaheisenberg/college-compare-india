import pandas as pd

def get_college_data():
    jee_data = [
        # NITs
        {"college": "NIT Trichy", "branch": "Computer Science", "category": "General", "exam": "JEE Main", "opening_rank": 1200, "closing_rank": 2500, "state": "Tamil Nadu", "type": "NIT"},
        {"college": "NIT Trichy", "branch": "Electronics", "category": "General", "exam": "JEE Main", "opening_rank": 2500, "closing_rank": 4500, "state": "Tamil Nadu", "type": "NIT"},
        {"college": "NIT Warangal", "branch": "Computer Science", "category": "General", "exam": "JEE Main", "opening_rank": 1500, "closing_rank": 3000, "state": "Telangana", "type": "NIT"},
        {"college": "NIT Warangal", "branch": "Mechanical", "category": "General", "exam": "JEE Main", "opening_rank": 4000, "closing_rank": 7000, "state": "Telangana", "type": "NIT"},
        {"college": "NIT Surathkal", "branch": "Computer Science", "category": "General", "exam": "JEE Main", "opening_rank": 2000, "closing_rank": 4000, "state": "Karnataka", "type": "NIT"},
        {"college": "NIT Calicut", "branch": "Computer Science", "category": "General", "exam": "JEE Main", "opening_rank": 3000, "closing_rank": 5500, "state": "Kerala", "type": "NIT"},
        {"college": "NIT Rourkela", "branch": "Computer Science", "category": "General", "exam": "JEE Main", "opening_rank": 3500, "closing_rank": 6000, "state": "Odisha", "type": "NIT"},
        {"college": "NIT Allahabad", "branch": "Computer Science", "category": "General", "exam": "JEE Main", "opening_rank": 4000, "closing_rank": 7000, "state": "Uttar Pradesh", "type": "NIT"},
        {"college": "NIT Jaipur", "branch": "Computer Science", "category": "General", "exam": "JEE Main", "opening_rank": 4500, "closing_rank": 8000, "state": "Rajasthan", "type": "NIT"},
        {"college": "NIT Bhopal", "branch": "Computer Science", "category": "General", "exam": "JEE Main", "opening_rank": 5000, "closing_rank": 9000, "state": "Madhya Pradesh", "type": "NIT"},
        # OBC
        {"college": "NIT Trichy", "branch": "Computer Science", "category": "OBC", "exam": "JEE Main", "opening_rank": 800, "closing_rank": 1500, "state": "Tamil Nadu", "type": "NIT"},
        {"college": "NIT Warangal", "branch": "Computer Science", "category": "OBC", "exam": "JEE Main", "opening_rank": 1000, "closing_rank": 2000, "state": "Telangana", "type": "NIT"},
        # SC
        {"college": "NIT Trichy", "branch": "Computer Science", "category": "SC", "exam": "JEE Main", "opening_rank": 300, "closing_rank": 800, "state": "Tamil Nadu", "type": "NIT"},
        {"college": "NIT Warangal", "branch": "Computer Science", "category": "SC", "exam": "JEE Main", "opening_rank": 400, "closing_rank": 1000, "state": "Telangana", "type": "NIT"},
        # IIITs
        {"college": "IIIT Hyderabad", "branch": "Computer Science", "category": "General", "exam": "JEE Main", "opening_rank": 500, "closing_rank": 1200, "state": "Telangana", "type": "IIIT"},
        {"college": "IIIT Allahabad", "branch": "Computer Science", "category": "General", "exam": "JEE Main", "opening_rank": 2000, "closing_rank": 4000, "state": "Uttar Pradesh", "type": "IIIT"},
        {"college": "IIIT Delhi", "branch": "Computer Science", "category": "General", "exam": "JEE Main", "opening_rank": 1000, "closing_rank": 2500, "state": "Delhi", "type": "IIIT"},
        {"college": "IIIT Bangalore", "branch": "Computer Science", "category": "General", "exam": "JEE Main", "opening_rank": 1500, "closing_rank": 3500, "state": "Karnataka", "type": "IIIT"},
        # GFTIs
        {"college": "Delhi Technological University", "branch": "Computer Science", "category": "General", "exam": "JEE Main", "opening_rank": 1000, "closing_rank": 3000, "state": "Delhi", "type": "GFTI"},
        {"college": "NSUT Delhi", "branch": "Computer Science", "category": "General", "exam": "JEE Main", "opening_rank": 1500, "closing_rank": 4000, "state": "Delhi", "type": "GFTI"},
    ]

    cuet_data = [
        {"college": "Delhi University - Hindu College", "branch": "Computer Science", "category": "General", "exam": "CUET", "opening_score": 180, "closing_score": 200, "state": "Delhi", "type": "Central University"},
        {"college": "Delhi University - Hansraj College", "branch": "Computer Science", "category": "General", "exam": "CUET", "opening_score": 175, "closing_score": 198, "state": "Delhi", "type": "Central University"},
        {"college": "BHU Varanasi", "branch": "Computer Science", "category": "General", "exam": "CUET", "opening_score": 170, "closing_score": 195, "state": "Uttar Pradesh", "type": "Central University"},
        {"college": "BHU Varanasi", "branch": "Electronics", "category": "General", "exam": "CUET", "opening_score": 160, "closing_score": 185, "state": "Uttar Pradesh", "type": "Central University"},
        {"college": "JNU Delhi", "branch": "Computer Science", "category": "General", "exam": "CUET", "opening_score": 165, "closing_score": 192, "state": "Delhi", "type": "Central University"},
        {"college": "Jamia Millia Islamia", "branch": "Computer Science", "category": "General", "exam": "CUET", "opening_score": 155, "closing_score": 185, "state": "Delhi", "type": "Central University"},
        {"college": "Hyderabad Central University", "branch": "Computer Science", "category": "General", "exam": "CUET", "opening_score": 150, "closing_score": 180, "state": "Telangana", "type": "Central University"},
        {"college": "Pondicherry University", "branch": "Computer Science", "category": "General", "exam": "CUET", "opening_score": 140, "closing_score": 170, "state": "Puducherry", "type": "Central University"},
        # OBC
        {"college": "Delhi University - Hindu College", "branch": "Computer Science", "category": "OBC", "exam": "CUET", "opening_score": 160, "closing_score": 185, "state": "Delhi", "type": "Central University"},
        {"college": "BHU Varanasi", "branch": "Computer Science", "category": "OBC", "exam": "CUET", "opening_score": 155, "closing_score": 180, "state": "Uttar Pradesh", "type": "Central University"},
        # SC
        {"college": "Delhi University - Hindu College", "branch": "Computer Science", "category": "SC", "exam": "CUET", "opening_score": 140, "closing_score": 165, "state": "Delhi", "type": "Central University"},
        {"college": "BHU Varanasi", "branch": "Computer Science", "category": "SC", "exam": "CUET", "opening_score": 135, "closing_score": 160, "state": "Uttar Pradesh", "type": "Central University"},
    ]

    return pd.DataFrame(jee_data), pd.DataFrame(cuet_data)