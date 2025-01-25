import API_Raspberry

# API_Raspberry.dweet_for("scores", {'player': "John", 'score': 1300})
# API_Raspberry.dweet_for("scores", {'player': "Cyril", 'score': 4500})
# API_Raspberry.dweet_for("scores", {'player': "Marius", 'score': 3000})
# API_Raspberry.dweet_for("scores", {'player': "Tom", 'score': 3700})

# API_Raspberry.delete_all_dweets_for("scores")
print(API_Raspberry.get_data("scores"))