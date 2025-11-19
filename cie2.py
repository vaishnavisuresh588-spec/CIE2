import sys

if len(sys.argv) == 5:
    medicine_name = sys.argv[1]
    dosage = sys.argv[2]
    frequency = float(sys.argv[3])
    period = int(sys.argv[4])
else:
    medicine_name = "paracetamol"
    dosage = "2mg"
    frequency = 2.0
    period = 3
    print("Using default values for medicine_name, dosage, frequency and period")

print("MEDICINE PRESCRIPTION LABEL")
print("Medicine Name: ", medicine_name)
print("Dosage of the tablet: ", dosage)
print("Frequency of the tablets: ", frequency)
print("Number of days to consume: ", period)
print("THANK YOU, GET WELL SOON!")
