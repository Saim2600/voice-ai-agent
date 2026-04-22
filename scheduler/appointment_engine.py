appointments = []

def check_availability(doctor, date):
    slots = ["10:00", "12:00", "15:00"]
    booked = [a["time"] for a in appointments if a["doctor"] == doctor and a["date"] == date]
    return [s for s in slots if s not in booked]

def book_appointment(patient_id, doctor, date, time):
    for a in appointments:
        if a["doctor"] == doctor and a["date"] == date and a["time"] == time:
            return "Slot already booked"

    appointments.append({
        "patient": patient_id,
        "doctor": doctor,
        "date": date,
        "time": time
    })

    return f"Booked with {doctor} on {date} at {time}"

def cancel_appointment(patient_id):
    global appointments
    appointments = [a for a in appointments if a["patient"] != patient_id]
    return "Appointment cancelled"