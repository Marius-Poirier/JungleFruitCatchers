import API_Raspberry

API_Raspberry.dweet_for("test", {"score": 1600, "name": "John"})
print(API_Raspberry.get_data("test"))
API_Raspberry.delete_all_dweets_for("test")