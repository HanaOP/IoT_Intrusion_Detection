print("=" * 65)
print("IOT IDS - FEATURE REDUNDANCY ANALYSIS SUMMARY")
print("=" * 65)

print("\n1. CONSTANT FEATURES")
print("Telnet : Constant (all values are 0)")
print("IRC    : Constant (all values are 0)")
print("Decision: Exclude both")

print("\n2. IDENTICAL FEATURES")
print("LLC   : Identical to IPv across all three datasets")
print("Srate : Identical to Rate across all three datasets")
print("Decision: Exclude LLC and Srate")

print("\n3. HIGHLY CORRELATED FEATURES")
print("IAT, Number, Weight       : Retain for now")
print("TCP flag-related features : Retain for now")
print("Tot sum, AVG, Tot size, Magnitue : Retain for now")
print("Max, Std, Radius          : Retain for now")

print("\n4. FINAL FEATURE COUNT")
print("Original features       : 46")
print("Excluded features       : 4")
print("Remaining candidates    : 42")

print("\n5. IMPORTANT OBSERVATION")
print("High correlation does not mean identical features.")
print("Further class-wise analysis is required.")

print("\n" + "=" * 65)
print("END OF FEATURE ANALYSIS SUMMARY")
print("=" * 65)