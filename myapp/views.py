import os
import smtplib
from _pydatetime import datetime
from  django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.hashers import make_password
from django.core.files.storage import FileSystemStorage
from django.shortcuts import render, redirect
# from myapp.blockchain import contract, w3
from myapp.blockchain import contract, w3
from myapp.models import *


def login_get(request):
    return render(request, 'login.html')


def login_post(request):
    username = request.POST['username']
    password = request.POST['password']
    if not username or not password:
        messages.warning(request, 'user and password required')
        return redirect('/myapp/login_get/')
    check = authenticate(request, username=username, password=password)
    if check is not None:
        login(request, check)
        if check.groups.filter(name='Admin').exists():
            return redirect('/myapp/admin_home_get/')

        elif check.groups.filter(name='Hospital').exists():
            print('hellooooo')
            if Hospital.objects.filter(AUTHUSER_id=check.id,status='Approved'):
                print('hiiiiii')
                return redirect('/myapp/hospital_home_get/')
            else:
                messages.warning(request, "Wait for admin approval")
                return redirect('/myapp/login_get/')
        elif check.groups.filter(name='Insurancecompany').exists():
            if Insurancecompany.objects.filter(AUTHUSER=check.id,status='Approved'):
                return redirect('/myapp/insurance_home_get/')
            else:
                messages.warning(request, "Wait for admin approval")
                return redirect('/myapp/login_get/')
        elif check.groups.filter(name='Patient').exists():
            return redirect('/myapp/patient_home/')
        else:
            return redirect('/myapp/login_get/')
    else:
        return redirect('/myapp/login_get/')


# ------------ADMIN

@login_required(login_url='/myapp/login_get/')
def changepassword_get(request):
    return render(request, 'admin/changepassword.html')


def approve_hospital(request, id):
    Hospital.objects.filter(id=id).update(status='Approved')
    messages.success(request, "Hospital approved successfully")
    return redirect('/myapp/viewhospital_get/')


def rejected_hospital(request, id):
    Hospital.objects.filter(id=id).update(status='Rejected')
    messages.success(request, "Hospital rejected successfully")
    return redirect('/myapp/viewhospital_get/')


def approve_Insurancecompany(request, id):
    Insurancecompany.objects.filter(id=id).update(status='Approved')
    messages.success(request, "Insurance company approved successfully")
    return redirect('/myapp/viewinsurance_get/')


def rejected_Insurancecompany(request, id):
    Insurancecompany.objects.filter(id=id).update(status='Rejected')
    messages.success(request, "Insurance company rejected successfully")
    return redirect('/myapp/viewinsurance_get/')

@login_required(login_url='/myapp/login_get/')
def changepassword_get(request):
    return render(request, 'admin/changepassword.html')


def changepassword_post(request):
    Currentpassword = request.POST['Currentpassword']
    newpassword = request.POST['newpassword']
    confirmpassword = request.POST['confirmpassword']

    a = request.user
    if a.check_password(Currentpassword):
        if newpassword == confirmpassword:
            a.set_password(newpassword)
            a.save()
            logout(request)
            return redirect('/myapp/login_get/')
        else:
            messages.warning(request, 'new password and confirm password must be same')
            return redirect('/myapp/changepassword_get/')
    else:
        messages.warning(request, 'Invalid password')
        return redirect('/myapp/changepassword_get/')

@login_required(login_url='/myapp/login_get/')
def sendreply_get(request, id):
    a = Complaint.objects.get(id=id)
    return render(request, 'admin/sendreply.html', {'data': a})


def sendreplay_post(request):
    id = request.POST['id']
    replay = request.POST['replay']

    a = Complaint.objects.get(id=id)
    a.Reply = replay
    a.Status = 'replied'
    a.save()
    messages.success(request,'replay sented successfully')
    return redirect('/myapp/viewcomplaint_get/')

@login_required(login_url='/myapp/login_get/')
def viewcomplaint_get(request):
    a = Complaint.objects.all().order_by("-id")
    return render(request, 'admin/viewcomplaint.html', {'data': a})

@login_required(login_url='/myapp/login_get/')
def viewhospital_get(request):
    a = Hospital.objects.all().order_by("-id")
    return render(request, 'admin/viewhospital.html', {'data': a})

@login_required(login_url='/myapp/login_get/')
def viewinsurance_get(request):
    a = Insurancecompany.objects.all().order_by("-id")
    return render(request, 'admin/viewinsurance.html', {'data': a})

@login_required(login_url='/myapp/login_get/')
def viewpatient_get(request):
    a = Patient.objects.all().order_by("-id")
    return render(request, 'admin/viewpatient.html', {'data': a})

@login_required(login_url='/myapp/login_get/')
def viewreviews_get(request):
    a = Review.objects.all().order_by("-id")
    return render(request, 'admin/viewreviews.html', {'data': a})

@login_required(login_url='/myapp/login_get/')
def admin_home_get(request):
    return render(request, 'admin/admin_home.html')


def logout_get(request):
    logout(request)
    return redirect('/myapp/login_get/')


# hospital
@login_required(login_url='/myapp/login_get/')
def hospital_home_get(request):
    return render(request, 'hospital/hospital_home.html')


@login_required(login_url='/myapp/login_get/')
def add_doctor_get(request):
    a=Department.objects.all()
    return render(request, 'hospital/adddoctor.html',{'data':a})

def add_doctor_post(request):
    name=request.POST['name']
    Qualification=request.POST['Qualification']
    Specilisation=request.POST['Specialisation']
    Experience=request.POST['Experience']
    email=request.POST['email']
    Phone=request.POST['Phone']
    gender=request.POST['gender']
    DOB=request.POST['DOB']
    pin=request.POST['pin']
    department=request.POST['department']
    place=request.POST['place']
    post=request.POST['post']
    distric=request.POST['distric']
    Qualification_certificate=request.FILES['Qualification_certificate']

    from datetime import datetime
    fs1 = FileSystemStorage()
    date1 = datetime.now().strftime("%Y%m%d%H%M%S") + ".pdf"
    fs1.save(date1, Qualification_certificate)
    path1 = fs1.url(date1)

    photo = request.FILES['photo']
    from datetime import datetime
    fs = FileSystemStorage()
    date = datetime.now().strftime("%Y%m%d%H%M%S") + ".jpg"
    fs.save(date,photo)
    path = fs.url(date)

    obj=Doctor()
    obj.Name=name
    obj.Email=email
    obj.Phone=Phone
    obj.Qualification=Qualification
    obj.Qualification_certificate=path1
    obj.Specialisation=Specilisation
    obj.Experience=Experience
    obj.Gender=gender
    obj.Dob=DOB
    obj.Pin=pin
    obj.Place=place
    obj.DEPARTMENT_id=department
    obj.Post=post
    obj.District=distric
    obj.Photo=path
    obj.HOSPITAL=Hospital.objects.get(AUTHUSER=request.user)
    obj.save()
    messages.success(request,'Doctor added successfullly')
    return redirect('/myapp/hospital_viewdoctor_get/')


@login_required(login_url='/myapp/login_get/')
def add_department_get(request):
    return render(request, 'hospital/add department.html')

def add_department_post(request):
    Name=request.POST['name']
    HeadOfDepartment=request.POST['HeadOfDepartment']
    Description=request.POST['Description']


    if Department.objects.filter(Name=Name,HOSPITAL__AUTHUSER=request.user).exists():
        messages.warning(request,"department already exixt")
        return redirect('/myapp/add_department_get/')

    a=Department()
    a.Name=Name
    a.HeadOfDepartment=HeadOfDepartment
    a.Description=Description
    a.HOSPITAL=Hospital.objects.get(AUTHUSER_id=request.user)
    a.save()
    return redirect('/myapp/hosptal_view_department_get/')


def delete_dep(request,id):
    Department.objects.get(id=id).delete()
    return redirect('/myapp/hosptal_view_department_get/')


@login_required(login_url='/myapp/login_get/')
def edit_department_get(request,id):
    a=Department.objects.get(id=id)
    return render(request, 'hospital/edit dep.html',{'data':a})


def edit_department_post(request):
    Name=request.POST['name']
    HeadOfDepartment=request.POST['HeadOfDepartment']
    Description=request.POST['Description']
    id=request.POST['id']


    a=Department.objects.get(id=id)
    a.Name=Name
    a.HeadOfDepartment=HeadOfDepartment
    a.Description=Description
    a.save()
    return redirect('/myapp/hosptal_view_department_get/')


@login_required(login_url='/myapp/login_get/')
def hosptal_view_department_get(request):
    a = Department.objects.filter(HOSPITAL__AUTHUSER_id=request.user.id)
    return render(request, 'hospital/view department.html', {'data': a})


def doctor_profile(request, id):
    doctor = Doctor.objects.get(id=id)
    return render(request, 'hospital/doctorprofile.html', {'doctor': doctor})

@login_required(login_url='/myapp/login_get/')
def hospital_editdoctor(request,id):
    data=Doctor.objects.get(id=id)
    data1=Department.objects.all()
    return render(request,'hospital/editdoctor.html',{'data':data,'data1':data1})

def hospital_edit_doctor_post(request):
    name=request.POST['name']
    Qualification=request.POST['Qualification']
    Specilisation=request.POST['Specilisation']
    Experience=request.POST['Experience']
    email=request.POST['email']
    Phone=request.POST['Phone']
    gender=request.POST['gender']
    DOB=request.POST['DOB']
    pin=request.POST['pin']
    place=request.POST['place']
    post=request.POST['post']
    distric=request.POST['distric']
    department=request.POST['department']
    id=request.POST['id']

    obj=Doctor.objects.get(id=id)


    if 'photo' in request.FILES:
        from datetime import datetime
        photo = request.FILES['photo']
        fs = FileSystemStorage()
        date = datetime.now().strftime("%Y%m%d%H%M%S") + ".jpg"
        fs.save(date,photo)
        path = fs.url(date)
        obj.Photo = path
        obj.save()

    if 'Qualification_certificate' in request.FILES:
        from datetime import datetime
        Qualification_certificate = request.FILES['Qualification_certificate']
        from datetime import datetime
        fs1 = FileSystemStorage()
        date1 = datetime.now().strftime("%Y%m%d%H%M%S") + ".pdf"
        fs1.save(date1, Qualification_certificate)
        path1 = fs1.url(date1)
        obj.Qualification_certificate = path1
        obj.save()

    obj.Name=name
    obj.Email=email
    obj.Phone=Phone
    obj.Qualification=Qualification
    obj.Specialisation=Specilisation
    obj.Experience=Experience
    obj.DEPARTMENT_id=department
    obj.Gender=gender
    obj.Dob=DOB
    obj.Pin=pin
    obj.Place=place
    obj.Post=post
    obj.District=distric
    obj.save()
    messages.success(request,'Doctor edited successfullly')
    return redirect('/myapp/hospital_viewdoctor_get/')

def hospital_delete_doctor(request,id):
    Doctor.objects.get(id=id).delete()
    return redirect('/myapp/hospital_viewdoctor_get/')


def patient_delete_appointment(request,id):
    Appointment.objects.get(id=id).delete()
    return redirect('/myapp/patient_viewappointment_get/')


@login_required(login_url='/myapp/login_get/')
def hospital_changepassword_get(request):
    return render(request, 'hospital/changepassword.html')


@login_required(login_url='/myapp/login_get/')
def hospital_changepassword_post(request):
    Currentpassword = request.POST['currentpassword']
    newpassword = request.POST['newpassword']
    confirmpassword = request.POST['confirmpassword']

    a = request.user
    if a.check_password(Currentpassword):
        if newpassword == confirmpassword:
            a.set_password(newpassword)
            a.save()
            logout(request)
            return redirect('/myapp/login_get/')
        else:
            messages.warning(request, 'new password and confirm password must be same')
            return redirect('/myapp/hospital_changepassword_get/')
    else:
        messages.warning(request, 'Invalid password')
        return redirect('/myapp/hospital_changepassword_get/')


@login_required(login_url='/myapp/login_get/')
def hospital_editprofile_get(request):
    a = Hospital.objects.get(AUTHUSER=request.user)
    return render(request, 'hospital/Editprofile.html',{"data":a})


def hospital_editprofile_post(request):
    Name = request.POST['Name']
    phone = request.POST['phone']
    pin = request.POST['pin']
    place = request.POST['place']
    post = request.POST['post']
    district = request.POST['district']

    u=Hospital.objects.filter(Phone=phone).exclude(AUTHUSER=request.user)
    if u.exists():
        messages.warning(request, 'phone number already in use')
        return redirect('/myapp/hospital_editprofile_get/')

    from datetime import datetime
    a = Hospital.objects.get(AUTHUSER=request.user)
    a.Name = Name
    a.Phone= phone
    if 'photo' in request.FILES:
        photo = request.FILES['photo']
        fs=FileSystemStorage()
        date=datetime.now().strftime("%Y%m%d%H%M%S")+".jpg"
        fs.save(date,photo)
        path=fs.url(date)
        a.Photo= path
        a.save()
    a.Pin=pin
    a.Place = place
    a.Post = post
    a.District = district
    a.save()
    messages.success(request,'Profile Updated')
    return redirect("/myapp/hospital_viewprofile_get/")


@login_required(login_url='/myapp/login_get/')
def hospital_shedule_get(request):
    a=Doctor.objects.filter(HOSPITAL__AUTHUSER=request.user)
    return render(request, 'hospital/addschedule.html',{'data':a})

def hospital_addshedule_post(request):
    From_time=request.POST['From_time']
    To_time=request.POST['To_time']
    Day=request.POST['Day']
    Date=request.POST['Date']
    DOCTOR=request.POST['Doctor']

    a=Schedule()
    a.From_time=From_time
    a.To_time=To_time
    a.Day=Day
    a.Date=Date
    a.DOCTOR_id=DOCTOR
    a.save()
    messages.success(request,'Schedule added successfullly')
    return redirect('/myapp/viewschedule_get/')

@login_required(login_url='/myapp/login_get/')
def hospital_edit_shedule_get(request,id):
    a=Doctor.objects.all()
    b=Schedule.objects.get(id=id)
    return render(request, 'hospital/edit_schedule.html',{'data':b,'data1':a})

def hospital_editshedule_post(request):
    From_time=request.POST['From_time']
    To_time=request.POST['To_time']
    Day=request.POST['Day']
    Date=request.POST['Date']
    DOCTOR=request.POST['Doctor']
    id=request.POST['id']

    a=Schedule.objects.get(id=id)
    a.From_time=From_time
    a.To_time=To_time
    a.Day=Day
    a.Date=Date
    a.DOCTOR_id=DOCTOR
    a.save()
    messages.success(request,'Schedule edited successfullly')
    return redirect('/myapp/viewschedule_get/')

def hospital_delete_schedule(request,id):
    Schedule.objects.get(id=id).delete()
    messages.success(request,'Schedule delete successfullly')
    return redirect('/myapp/viewschedule_get/')

@login_required(login_url='/myapp/login_get/')
def viewschedule_get(request):
    a = Schedule.objects.all()
    return render(request, 'hospital/viewschedule.html', {'data': a})

def hospital_signup_get(request):
    return render(request, 'hospital/signup.html')

def hospital_signup_post(request):
    Name = request.POST['Name']
    email = request.POST['email']
    phone = request.POST['phone']
    EstablishmentYear = request.POST['EstablishmentYear']
    HospitalType = request.POST['HospitalType']
    NABHAccreditationNo = request.POST['NABHAccreditationNo']

    photo = request.FILES['photo']

    fs=FileSystemStorage()
    from datetime import datetime
    date=datetime.now().strftime("%Y%m%d%H%M%S")+".jpg"
    fs.save(date,photo)
    path=fs.url(date)

    NABHCertificate = request.FILES['NABHCertificate']

    fs1 = FileSystemStorage()
    from datetime import datetime
    date1 = datetime.now().strftime("%Y%m%d%H%M%S") + ".pdf"
    fs1.save(date1, NABHCertificate)
    path1 = fs.url(date1)


    pin = request.POST['pin']
    place = request.POST['place']
    post = request.POST['post']
    district = request.POST['district']
    password = request.POST['password']
    ConfirmPassword = request.POST['confirm password']


    if password==ConfirmPassword:

        if User.objects.filter(username=email).exists():
            messages.warning(request, 'email already in use')
            return redirect('/myapp/hospital_signup_get/')

        user=User.objects.create(username=email,password=make_password(ConfirmPassword))
        user.groups.add(Group.objects.get(name="Hospital"))
        user.save()

        a = Hospital()
        a.Name = Name
        a.Email= email
        a.Phone= phone
        a.Photo= path
        a.Pin=pin
        a.Place = place
        a.EstablishmentYear = EstablishmentYear
        a.NABHAccreditationNo = NABHAccreditationNo
        a.NABHCertificate = path1
        a.HospitalType = HospitalType
        a.Post = post
        a.District = district
        a.status = "Pending"
        a.AUTHUSER = user
        a.save()
        messages.success(request,'Signup complete')
    return redirect('/myapp/login_get/')


@login_required(login_url='/myapp/login_get/')
def hospital_viewappointment_get(request,id):
    a=Appointment.objects.filter(SCHEDULE_id=id)
    return render(request, 'hospital/viewappointment.html',{'data':a})



def hospital_approved_appointment_get(request,id):
    Appointment.objects.filter(id=id).update(Status="Approved")
    messages.success(request,'Appointment approved successfully')
    return redirect('/myapp/viewschedule_get/')


def hospital_reject_appointment_get(request,id):
    Appointment.objects.filter(id=id).update(Status="Rejected")
    messages.success(request, 'Appointment rejected successfully')
    return redirect('/myapp/viewschedule_get/')


@login_required(login_url='/myapp/login_get/')
def hospital_add_health_record_get(request,pid,did):
    return render(request,'hospital/healthrecords.html',{'pid':pid,'did':did})

def hospital_add_health_record_post(request):
    pid = request.POST['pid']
    did = request.POST['did']
    file = request.FILES['file']

    # Get file extension
    ext = os.path.splitext(file.name)[1].lower()

    # Set file type based on extension
    if ext in ['.jpg', '.jpeg', '.png', '.gif']:
        file_type = "Image"
    elif ext in ['.mp4', '.avi', '.mov', '.mkv']:
        file_type = "Video"
    elif ext in ['.mp3', '.wav', '.aac']:
        file_type = "Audio"
    elif ext in ['.pdf', '.doc', '.docx', '.txt']:
        file_type = "Document"
    else:
        file_type = "Other"

    from datetime import datetime
    fs=FileSystemStorage()
    date = datetime.now().strftime("%Y%m%d%H%M%S")
    filename = date + ext
    fs.save(filename, file)
    path = fs.url(filename)

    if file_type == 'Image':
        type='Image'

    elif file_type == 'Video':
        type='Video'

    elif file_type == 'Document':
        type='Document'

    else:
        type='Other'

    d = datetime.now().date()
    t = datetime.now().time()

    print(type,' - type')
    try:
        tx_hash = contract.functions.addHealth(str(path), str(d),str(t),str(type),int(pid),int(did)).transact()
        w3.eth.wait_for_transaction_receipt(tx_hash)
        message = "added successfully."
        print(message)
    except Exception as e:
        message = "Error: " + str(e)
        print(message)

    return redirect('/myapp/viewschedule_get/')



@login_required(login_url='/myapp/login_get/')
def hospital_viewdoctor_get(request):
    a=Doctor.objects.filter(HOSPITAL__AUTHUSER=request.user)
    return render(request, 'hospital/viewdoctor.html',{'data':a})


@login_required(login_url='/myapp/login_get/')
def hospital_viewprofile_get(request):
    a=Hospital.objects.get(AUTHUSER=request.user)
    return render(request, 'hospital/viewprofile.html',{'data':a})


#Insurance



def Insurancecompany_signup_get(request):
    return render(request, 'Insurence/signup.html')

def Insurancecompany_signup_post(request):
    Name = request.POST['Name']
    email = request.POST['Email']
    phone = request.POST['Phone']
    License_number = request.POST['License_number']
    Photo = request.FILES['Photo']

    fs = FileSystemStorage()
    from datetime import datetime
    date = datetime.now().strftime("%Y%m%d%H%M%S") + ".jpg"
    fs.save(date, Photo)
    path = fs.url(date)

    IRDAI_certificate = request.FILES['IRDAI_certificate']

    fs1 = FileSystemStorage()
    from datetime import datetime
    date1 = datetime.now().strftime("%Y%m%d%H%M%S") + ".pdf"
    fs1.save(date1, IRDAI_certificate)
    path1 = fs1.url(date1)

    registration_certificate = request.FILES['registration_certificate']

    fs2 = FileSystemStorage()
    from datetime import datetime
    date2 = datetime.now().strftime("%Y%m%d%H%M%S") + ".pdf"
    fs1.save(date2, registration_certificate)
    path2 = fs2.url(date2)

    pin = request.POST['Pin']
    place = request.POST['Place']
    post = request.POST['Post']
    district = request.POST['District']
    password = request.POST['password']
    ConfirmPassword = request.POST['confirm password']


    if password==ConfirmPassword:

        if User.objects.filter(username=email).exists():
            messages.warning(request, 'email already in use')
            return redirect('/myapp/Insurancecompany_signup_get/')

        user=User.objects.create(username=email,password=make_password(ConfirmPassword))
        user.groups.add(Group.objects.get(name="Insurancecompany"))
        user.save()

        a = Insurancecompany()
        a.Name = Name
        a.Email= email
        a.Phone= phone
        a.Photo= path
        a.Pin=pin
        a.Place = place
        a.License_number = License_number
        a.IRDAI_certificate = path1
        a.registration_certificate = path2
        a.Post = post
        a.status = "Pending"
        a.District = district
        a.AUTHUSER = user
        a.save()
        messages.success(request,'Signup complete')
    return redirect('/myapp/login_get/')

@login_required(login_url='/myapp/login_get/')
def insurance_home_get(request):
    return render(request, 'Insurence/insurance_home.html')

@login_required(login_url='/myapp/login_get/')
def Insurance_viewprofile_get(request):
    a=Insurancecompany.objects.get(AUTHUSER=request.user)
    return render(request, 'Insurence/Insu_viewprofile.html',{'data':a})


@login_required(login_url='/myapp/login_get/')
def add_policies_get(request):
    return render(request, 'Insurence/add_policies.html')

def add_policies_post(request):
    Name = request.POST['name']
    Purpose = request.POST['Purpose']
    Claim_date = request.POST['Claim_date']
    Claim_amount = request.POST['Claim_Amount']
    Terms_and_conditions = request.FILES['Terms_and_conditions']
    Policy_code = request.POST['Policy_code']

    fs = FileSystemStorage()
    from datetime import datetime
    date = datetime.now().strftime("%Y%m%d%H%M%S") + ".jpg"
    fs.save(date, Terms_and_conditions)
    path = fs.url(date)


    a = Policy()
    a.Name = Name
    a.Purpose= Purpose
    a.Terms_and_conditions= path
    a.Policy_code= Policy_code
    a.Claim_date= Claim_date
    a.Claim_amount= Claim_amount
    a.INSURANCECOMPANY=Insurancecompany.objects.get(AUTHUSER=request.user)
    a.save()
    messages.success(request,'Signup complete')
    return redirect('/myapp/view_policies_get/')


@login_required(login_url='/myapp/login_get/')
def view_policies_get(request):
    a=Policy.objects.filter(INSURANCECOMPANY__AUTHUSER_id=request.user.id)
    return render(request, 'Insurence/view_policies.html',{'data':a})


@login_required(login_url='/myapp/login_get/')
def edit_policies_get(request,id):
    a=Policy.objects.get(id=id)
    return render(request, 'Insurence/edit_policies.html',{'data':a})

def edit_policies_post(request):
    Name = request.POST['name']
    Purpose = request.POST['Purpose']
    Claim_date = request.POST['Claim_date']
    Claim_amount = request.POST['Claim_Amount']
    Policy_code = request.POST['Policy_code']
    id = request.POST['id']
    a = Policy.objects.get(id=id)



    if 'Terms_and_conditions' in request.FILES:
        Terms_and_conditions = request.FILES['Terms_and_conditions']
        fs=FileSystemStorage()
        date=datetime.now().strftime("%Y%m%d%H%M%S")+".jpg"
        fs.save(date,Terms_and_conditions)
        path=fs.url(date)
        a.Terms_and_conditions= path
        a.save()

    a.Name = Name
    a.Policy_code = Policy_code
    a.Purpose= Purpose
    a.Claim_date= Claim_date
    a.Claim_amount= Claim_amount
    a.save()
    messages.success(request,'Signup complete')
    return redirect('/myapp/view_policies_get/')

@login_required(login_url='/myapp/login_get/')
def policy_request_get(request):
    a=Request.objects.all()
    return render(request, 'Insurence/view_request.html',{'data':a})

def Insurence_delete_policy(request,id):
    Policy.objects.get(id=id).delete()
    return redirect('/myapp/view_policies_get/')


def approve_insurance_request(request, id):
    Request.objects.filter(id=id).update(status='Approved')
    messages.success(request, 'Approved successfully')
    return redirect('/myapp/viewhospital_get/')


def rejected_insurance_request(request, id):
    Request.objects.filter(id=id).update(status='Rejected')
    messages.success(request, 'Rejected successfully')
    return redirect('/myapp/viewhospital_get/')

@login_required(login_url='/myapp/login_get/')
def Insurence_changepassword_get(request):
    return render(request, 'Insurence/Insu_changepassword.html')

@login_required(login_url='/myapp/login_get/')
def Insurence_Edit_profile_get(request):
    a=Insurancecompany.objects.get(AUTHUSER=request.user)
    return render(request,'Insurence/Insu_Editprofile.html',{'data':a})

def Insurancecompany_Edit_profile_post(request):
    Name = request.POST['Name']
    email = request.POST['Email']
    phone = request.POST['Phone']
    pin = request.POST['Pin']
    place = request.POST['Place']
    post = request.POST['Post']
    district = request.POST['District']
    a = Insurancecompany.objects.get(AUTHUSER=request.user)


    if 'Photo' in request.FILES:
        photo = request.FILES['Photo']
        fs = FileSystemStorage()
        from datetime import datetime
        date = datetime.now().strftime("%Y%m%d%H%M%S") + ".jpg"
        fs.save(date, photo)
        path = fs.url(date)
        a.Photo= path
        a.save()

    a.Name = Name
    a.Email= email
    a.Phone= phone
    a.Pin=pin
    a.Place = place
    a.Post = post
    a.District = district
    a.save()
    messages.success(request,'Edited')
    return redirect('/myapp/Insurance_viewprofile_get/')


def Insurence_changepassword_post(request):
    currentpassword =request.POST['currentpassword']
    newpassword = request.POST['newpassword']
    confirmpassword = request.POST['confirmpassword']

    a = request.user
    if a.check_password(currentpassword):
        if newpassword == confirmpassword:
            a.set_password(newpassword)
            a.save()
            logout(request)
            return redirect('/myapp/login_get/')
        else:
            messages.warning(request, 'new password and confirm password must be same')
            return redirect('/myapp/Insurence_changepassword_get/')
    else:
        messages.warning(request, 'Invalid password')
        return redirect('/myapp/Insurence_changepassword_get/')




@login_required(login_url='/myapp/login_get/')
def patient_home(request):
    return render(request, 'Patient/home_patient.html')

@login_required(login_url='/myapp/login_get/')
def patient_viewprofile_get(request):
    from datetime import datetime
    date = datetime.now().strftime("%Y%m%d%H%M%S") + ".jpg"
    a=Patient.objects.get(AUTHUSER=request.user)
    print(a,'gxg')
    return render(request, 'Patient/patient_viewprofile.html',{'data':a})


def Patient_signup_get(request):
    return render(request, 'Patient/signup.html')

def Patient_signup_post(request):
    Name = request.POST['Name']
    email = request.POST['email']
    phone = request.POST['Phone']
    photo = request.FILES['Photo']
    fs=FileSystemStorage()
    from datetime import datetime
    date = datetime.now().strftime("%Y%m%d%H%M%S") + ".jpg"
    fs.save(date,photo)
    path=fs.url(date)
    Aadhar = request.POST['Aadhar']
    Gender = request.POST['gender']
    Dob = request.POST['Dob']
    pin = request.POST['Pin']
    place = request.POST['Place']
    post = request.POST['Post']
    district = request.POST['District']
    password = request.POST['password']
    ConfirmPassword = request.POST['confirm password']


    if password==ConfirmPassword:

        if User.objects.filter(username=email).exists():
            messages.warning(request, 'email already in use')
            return redirect('/myapp/Patient_signup_get/')

        user=User.objects.create(username=email,password=make_password(ConfirmPassword))
        user.groups.add(Group.objects.get(name="Patient"))
        user.save()

        a = Patient()
        a.Name = Name
        a.Email= email
        a.Phone= phone
        a.Photo= path
        a.Aadhar= Aadhar
        a.Gender= Gender
        a.Dob= Dob
        a.Pin=pin
        a.Place = place
        a.Post = post
        a.District = district
        a.AUTHUSER = user
        a.save()
        messages.success(request,'Signup complete')
    return redirect('/myapp/login_get/')

@login_required(login_url='/myapp/login_get/')
def Patient_edit_profile(request,id):
    data=Patient.objects.get(id=id)
    return render(request,'Patient/edit_profile.html',{'data':data})

def Patient_edit_profile_post(request):
    name=request.POST['name']
    email=request.POST['email']
    Aadhar=request.POST['Aadhar']
    Phone=request.POST['Phone']
    gender=request.POST['gender']
    DOB=request.POST['DOB']
    pin=request.POST['pin']
    place=request.POST['place']
    post=request.POST['post']
    district=request.POST['district']
    id=request.POST['id']

    obj=Patient.objects.get(AUTHUSER=request.user)


    if 'Photo' in request.FILES:

        photo = request.FILES['Photo']
        print(photo)

        fs = FileSystemStorage()
        from datetime import datetime
        date = datetime.now().strftime("%Y%m%d%H%M%S") + ".jpg"
        fs.save(date,photo)
        path = fs.url(date)
        obj.Photo = path
        obj.save()

    obj.Name=name
    obj.Email=email
    obj.Phone=Phone
    obj.Aadhar=Aadhar
    obj.Gender=gender
    obj.Dob=DOB
    obj.Pin=pin
    obj.Place=place
    obj.Post=post
    obj.District=district
    obj.save()
    return redirect('/myapp/patient_viewprofile_get/')



@login_required(login_url='/myapp/login_get/')
def patient_viewhospital_get(request):
    a = Hospital.objects.all()
    return render(request, 'Patient/viewhospital.html', {'data': a})


@login_required(login_url='/myapp/login_get/')
def patient_view_departments(request,id):
    departments = Department.objects.filter(HOSPITAL_id=id)
    return render(request, 'patient/view department_pa.html', {'data': departments})


@login_required(login_url='/myapp/login_get/')
def patient_hospital_viewdoctor_get(request, id):
    doctors = Doctor.objects.filter(DEPARTMENT_id=id)
    return render(request, 'patient/view_doctors.html', {'data': doctors})

@login_required(login_url='/myapp/login_get/')
def patient_viewinsurance_get(request):
    a = Insurancecompany.objects.all()
    return render(request, 'Patient/viewinsurancep.html', {'data': a})

#
@login_required(login_url='/myapp/login_get/')
def patient_hospital_viewdoctor_get(request,id,hid):
    a=Doctor.objects.filter(DEPARTMENT_id=id,HOSPITAL_id=hid)
    return render(request, 'Patient/viewdoctor.html',{'data':a})

@login_required(login_url='/myapp/login_get/')
def patient_viewschedule_get(request,id):
    a = Schedule.objects.filter(DOCTOR_id=id)
    return render(request, 'Patient/viewschedule.html', {'data': a})

@login_required(login_url='/myapp/login_get/')
def patient_changepassword_get(request):
    return render(request, 'Patient/patient_changepassword.html')


def patient_changepassword_post(request):
    Currentpassword = request.POST['Currentpassword']
    newpassword = request.POST['newpassword']
    confirmpassword = request.POST['confirmpassword']
    a = request.user
    if a.check_password(Currentpassword):
        if newpassword == confirmpassword:
            a.set_password(newpassword)
            a.save()
            logout(request)
            return redirect('/myapp/login_get/')
        else:
            messages.warning(request, 'new password and confirm password must be same')
            return redirect('/myapp/patient_changepassword_get/')
    else:
        messages.warning(request, 'Invalid password')
        return redirect('/myapp/patient_changepassword_get/')

from datetime import datetime, timedelta
from django.contrib import messages
from django.shortcuts import redirect
from .models import Appointment, Patient, Schedule

def user_takeappointment_get(request, id):

    patient = Patient.objects.get(AUTHUSER_id=request.user.id)

    # 1️⃣ Check if same schedule already booked
    already = Appointment.objects.filter(
        PATIENT=patient,
        SCHEDULE_id=id
    ).exists()

    if already:
        messages.error(request, "You already booked appointment for this schedule.")
        return redirect('/myapp/patient_viewappointment_get/')

    # 2️⃣ Check approved appointment within 3 months
    three_months_ago = datetime.now() - timedelta(days=90)

    approved = Appointment.objects.filter(
        PATIENT=patient,
        Status='Approved'
    )

    for i in approved:
        try:
            app_date = datetime.strptime(str(i.Date), "%Y-%m-%d %H:%M:%S.%f")
        except:
            app_date = datetime.strptime(str(i.Date), "%Y-%m-%d")

        if app_date >= three_months_ago:
            messages.error(request, "You already have an approved appointment within 3 months.")
            return redirect('/myapp/patient_viewappointment_get/')

    # 3️⃣ Create appointment
    a = Appointment()
    a.PATIENT = patient
    a.SCHEDULE_id = id
    a.Status = 'Pending'
    a.Date = datetime.now()
    a.save()

    messages.success(request, "Appointment booked successfully")
    return redirect('/myapp/patient_viewappointment_get/')
# def user_takeappointment_get(request,id):
#     from datetime import datetime
#     a=Appointment()
#     a.PATIENT=Patient.objects.get(AUTHUSER_id=request.user.id)
#     a.SCHEDULE_id=id
#     a.Status='Pending'
#     a.Date=datetime.now().today()
#     a.save()
#     return redirect('/myapp/patient_viewappointment_get/')

@login_required(login_url='/myapp/login_get/')
def patient_viewappointment_get(request):
    a = Appointment.objects.filter(PATIENT__AUTHUSER_id=request.user)
    return render(request, 'Patient/viewappointment.html', {'data': a})

def patient_view_policy(request,id):
    a=Policy.objects.filter(INSURANCECOMPANY_id=id)
    return render(request,'Patient/viewpolicy.html',{'data':a})
from datetime import datetime

def patient_send_policy_request(request, policy_id):
    if request.method == "POST":

        date = datetime.now().strftime("%Y-%m-%d")   # ✅ convert to string

        patient = Patient.objects.get(AUTHUSER=request.user)

        tx_hash = contract.functions.sendPolicyRequest(
            date,
            patient.id,
            int(policy_id)   # ✅ ensure int
        ).transact()

        w3.eth.wait_for_transaction_receipt(tx_hash)

        return redirect('/myapp/patient_view_my_requests/')
        # return redirect('/myapp/patient_view_requests/')


def insurance_view_requests(request):
    request_ids = contract.functions.getAllPolicyRequestIds().call()

    data = []

    for rid in request_ids:
        req = contract.functions.getPolicyRequest(rid).call()

        data.append({
            "request_id": rid,
            "date": req[0],
            "status": req[1],
            "patient_id": req[2],
            "policy_id": req[3],
        })
    print(data,'fhfegfesjfesfh')
    return render(request, "Insurence/view_request.html", {"data": data})


def insurance_update_status(request, request_id, status):

    tx_hash = contract.functions.updatePolicyStatus(
        request_id,
        status
    ).transact()

    w3.eth.wait_for_transaction_receipt(tx_hash)

    return redirect('/myapp/insurance_view_requests/')


def patient_view_my_requests(request):
    patient = Patient.objects.get(AUTHUSER=request.user)
    request_ids = contract.functions.getAllPolicyRequestIds().call()

    data = []

    for rid in request_ids:
        req = contract.functions.getPolicyRequest(rid).call()

        if req[2] == patient.id:

            data.append({
                "request_id": rid,
                "date": req[0],
                "status": req[1],
                "policy_id": req[3],
            })

    return render(request, "Patient/view_my_request.html", {"data": data})


def patient_sent_complaint(request):
    return render(request,'Patient/sentcomplaint.html')

def sent_complaint_post(request):
    from datetime import datetime
    Complaints=request.POST['Complaint']
    a=Complaint()
    a.Complaint=Complaints
    a.Reply='Pending'
    a.Status='Pending'
    a.Date=datetime.now().today()
    a.PATIENT=Patient.objects.get(AUTHUSER=request.user)
    a.save()
    return redirect('/myapp/patient_view_reply/')

def patient_view_reply(request):
    a=Complaint.objects.filter(PATIENT__AUTHUSER=request.user)
    return render(request,'Patient/viewcomplaint.html',{'data':a})

def patient_sent_review(request,id):
    return render(request,'Patient/ratingreview.html',{"id":id})

def sent_review_post(request):
    from datetime import datetime
    review=request.POST['review']
    rating=request.POST['rating']
    id=request.POST['id']

    a=Review()
    a.PATIENT = Patient.objects.get(AUTHUSER=request.user)
    a.Review=review
    a.Rating=rating
    a.Date=datetime.now().today()
    a.INSURANCECOMPANY = Insurancecompany.objects.get(id=id)

    a.save()
    return redirect('/myapp/patient_home/')

@login_required(login_url='/myapp/login_get/')
def viewreview_get(request):
    a = Review.objects.filter(INSURANCECOMPANY__AUTHUSER=request.user)
    return render(request, 'Insurence/viewreview.html', {'data': a})

def view_health_records(request):

    user = request.user
    pid = Patient.objects.get(AUTHUSER=user).id
    list = []
    try:
        ids = contract.functions.getAllHealthIds().call()
        for health_id in ids:
            file, date, time, recordType, p_id, d_id = contract.functions.getHealth(health_id).call()
            if str(pid) == str(p_id):
                print(pid,'----------pid')
                print(p_id,'----------p_id')
                list.append({
                    "file":str(file),
                    "date":date,
                    "time": time,
                    "recordType": recordType,

                    "dname": Doctor.objects.get(id=d_id).Name,
                    "hname": Doctor.objects.get(id=d_id).HOSPITAL.Name,
                })
    except Exception as e:
        print("Error:", e)

    return render(request, "Patient/view_health_records.html", {"data": list})

def view_health_records_company(request,id):
    list = []
    try:
        ids = contract.functions.getAllHealthIds().call()
        for health_id in ids:
            file, date, time, recordType, p_id, d_id = contract.functions.getHealth(health_id).call()
            if str(id) == str(p_id):
                list.append({
                    "file":str(file),
                    "date":date,
                    "time": time,
                    "recordType": recordType,
                    "pname": Patient.objects.get(id=p_id).Name,
                    "pemail": Patient.objects.get(id=p_id).Email,
                    "pphone": Patient.objects.get(id=p_id).Phone,
                    "dname": Doctor.objects.get(id=d_id).Name,
                    "hname": Doctor.objects.get(id=d_id).HOSPITAL.Name,
                })
    except Exception as e:
        print("Error:", e)

    return render(request, "Insurence/view_health_records.html", {"data": list})



def forgot_password(request):
    return render(request,'forgetpassword.html')

def forgotpassword_post(request):
    email=request.POST['email']

    if User.objects.filter(username=email).exists():

        import random
        new_pass = random.randint(00000, 99999)
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login("leagaladvisorteam@gmail.com", " eugnxtyylwtqwlav")  # App Password
        to = email
        subject = "Test Email"
        body = "Your new password is " + str(new_pass)
        msg = f"Subject: {subject}\n\n{body}"
        server.sendmail("s@gmail.com", to, msg)  # Disconnect from the server
        server.quit()

        user = User.objects.get(username=email)
        user.set_password(str(new_pass))
        user.save()

        return redirect('/myapp/login_get/')
    else:
        messages.warning(request, 'email not  exists')
        return redirect('/myapp/forgot_password/')


