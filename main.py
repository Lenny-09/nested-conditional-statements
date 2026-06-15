medical_cause=input('did you have a medical cause?(y/n):')
if medical_cause=='y': #condition1
    print('you are allowed to take the exam')
else:
    atendance=int(input('enter the atendance of the student:'))
    if atendance>75: #condition2
        print('you are allowed to take the exam')
    else:
        print('you are not allowed to take the exam')