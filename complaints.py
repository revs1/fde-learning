def get_complaints_count(complaints):
    counts = {}

    for complaint in complaints:
        complaint_type = complaint.get("type", "unknown")
        if complaint_type in counts:
            counts[complaint_type] += 1
        else:
            counts[complaint_type] = 1

    return counts


complaints = [
    {"id": 1, "type": "network"},
    {"id": 2, "type": "billing"},
    {"id": 3, "type": "network"},
        {"id": 4, "type" : ""},
        {"id": 5, "type" : None},
         {"id": 6, "type": "schedule"},
            {"id": 7, "type": "repair"},
]

print(get_complaints_count(complaints))
