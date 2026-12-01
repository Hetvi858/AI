
print("===================================")
print("   MEDICAL EXPERT SYSTEM")
print("===================================")

print("\nEnter your symptoms (Yes/No):")

fever = input("Do you have fever? ").lower()
cough = input("Do you have cough? ").lower()
sneezing = input("Do you have sneezing? ").lower()
runny_nose = input("Do you have runny nose? ").lower()
headache = input("Do you have headache? ").lower()
sore_throat = input("Do you have sore throat? ").lower()
vomiting = input("Do you have vomiting? ").lower()
diarrhea = input("Do you have diarrhea? ").lower()

print("\n========== RESULT ==========")

# Rule 1
if sneezing == "yes" and runny_nose == "yes":
    print("Possible Suggestion: Allergy")
    print("Advice: Discuss persistent symptoms with a healthcare professional.")

# Rule 2
elif fever == "yes" and cough == "yes" and sore_throat == "yes":
    print("Possible Suggestion: Respiratory Infection")
    print("Advice: Consult a healthcare professional.")

# Rule 3
elif headache == "yes" and fever == "yes":
    print("Possible Suggestion: General Infection")
    print("Advice: Seek medical advice if symptoms continue.")

# Rule 4
elif vomiting == "yes" and diarrhea == "yes":
    print("Possible Suggestion: Gastrointestinal Illness")
    print("Advice: Seek medical advice, especially if symptoms are severe.")

# Rule 5
elif headache == "yes":
    print("Possible Suggestion: Headache")
    print("Advice: Consult a healthcare professional if it persists.")

else:
    print("No matching rule found.")
    print("Please consult a healthcare professional.")

print("\nThis system provides educational suggestions only.")
print("It does not provide a confirmed diagnosis.")
