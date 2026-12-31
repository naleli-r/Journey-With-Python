# Naleli Ramashamole
# Question 4
# 2 March 2023

from Patient import Patient
from Doctor import Doctor
from Appointment import Appointment
from datetime import datetime

def main():
    patient = []
    doctor = [] 
    appointment = []
    
    while True:
        print("Welcome to Chape Street Clinic. \n1. Add a patient/patients (p) \n2. Add doctor/doctors (b) \n3. Add appointment (a)\n4. Display (d)\n5. Quit (q)")
        
        option = input ('Enter your option: \n')
        
        if option == 'p':
            while True:
                name = input("Enter the patient's name:\n")
                age = input("Enter the patient's age:\n")
                id_no = input("Enter the patient's ID:\n")
                address = input("Enter the patient's address:\n")
                visits = str(input("Enter the number of visits to the hospital:\n"))
                
                add_p = input('Do you want to add another patient? (YES/NO)\n')
                
                if add_p =='YES':
                    patient.append(Patient(name, age, id_no, address, visits))
                else:
                    break
                
                
        elif option == 'b':
            while True:
                name_d = input("Enter the doctor's name: \n")
                age_d = input("Enter the doctor's age:\n")
                id_no_d = str(input("Enter the doctor's ID:\n"))
                address_d = input("Enter the doctor's address:\n")
                
                add_d = input('Do you want to add another doctor? (YES/NO)\n')
                
                if add_d =='YES':
                    doctor.append(Doctor(name_d, age_d, id_no_d, address_d))
                else:
                    break                
            
       
        elif option == 'a':
            while True:
                p_id = input("Enter the patient's ID: \n")
                d_id = input("Enter the doctor's ID: \n")
                memo = input("Enter the description of the appointment: \n") 
                now = datetime.now()
                time = now.strftime('%d/%m/%Y, %H:%M:%S')  
                
                add_a = input('Do you want to add another appointment? (YES/NO)\n')
                
                if add_a =='YES':
                    appointment.append(Appointment(p_id, d_id, memo, time))
                else:
                    break                
                
             
        elif option == 'd':
            for p in patient:
                print(p.name + ', ' + p.idno + ', ' + p.address + ', ' + p.visits + '.' ) 
                
            for d in doctor:
                print(d.name + ', ' + d.age + ', ' + d.idno + ', ' + d.address +'.')
            for ap in appointment:
                print(ap.pat +', ' + ap.doc + ', '  + ap.time + ', ' + ap.memo +'.')
        
        elif option == 'q':
            break
main()