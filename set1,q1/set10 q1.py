"""
SET 10 - Question 1:
Write a Python program to implement Fuzzy Logic for a simple temperature control system.
Define membership functions for Cold, Warm and Hot temperatures and determine the appropriate fan speed.
"""

def cold(temp):
    if temp <= 15: return 1.0
    if 15 < temp < 25: return (25 - temp) / 10.0
    return 0.0

def warm(temp):
    if 20 < temp < 25: return (temp - 20) / 5.0
    if 25 <= temp <= 30: return 1.0
    if 30 < temp < 35: return (35 - temp) / 5.0
    return 0.0

def hot(temp):
    if temp <= 30: return 0.0
    if 30 < temp < 40: return (temp - 30) / 10.0
    return 1.0

def fuzzy_fan_controller(temp):
    mu_cold = cold(temp)
    mu_warm = warm(temp)
    mu_hot = hot(temp)

    numerator = (mu_cold * 300) + (mu_warm * 600) + (mu_hot * 1000)
    denominator = mu_cold + mu_warm + mu_hot
    fan_speed = numerator / denominator if denominator != 0 else 0
    return mu_cold, mu_warm, mu_hot, fan_speed

if __name__ == "__main__":
    current_temp = 32.0
    c, w, h, speed = fuzzy_fan_controller(current_temp)
    print(f"Input Temperature: {current_temp}°C")
    print(f"Memberships -> Cold: {c:.2f}, Warm: {w:.2f}, Hot: {h:.2f}")
    print(f"Defuzzified Fan Speed: {speed:.2f} RPM")
