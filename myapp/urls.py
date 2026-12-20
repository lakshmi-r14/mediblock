"""mediblock URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

from myapp import views

urlpatterns = [
    path('admin_home_get/', views.admin_home_get),
    path('login_post/', views.login_post),
    path('login_get/', views.login_get),
    path('changepassword_get/', views.changepassword_get),
    path('changepassword_post/', views.changepassword_post),
    path('sendreply_get/<id>', views.sendreply_get),
    path('viewcomplaint_get/', views.viewcomplaint_get),
    path('viewhospital_get/', views.viewhospital_get),
    path('sendreplay_post/', views.sendreplay_post),
    path('viewinsurance_get/', views.viewinsurance_get),
    path('viewpatient_get/', views.viewpatient_get),
    path('viewreviews_get/', views.viewreviews_get),
    path('add_doctor_get/', views.add_doctor_get),
    path('add_doctor_post/', views.add_doctor_post),
    path('hospital_home_get/', views.hospital_home_get),
    path('hospital_changepassword_get/', views.hospital_changepassword_get),
    path('hospital_editprofile_get/', views.hospital_editprofile_get),
    path('hospital_editprofile_post/', views.hospital_editprofile_post),
    path('hospital_shedule_get/', views.hospital_shedule_get),
    path('hospital_addshedule_post/', views.hospital_addshedule_post),
    path('viewschedule_get/', views.viewschedule_get),
    path('hospital_signup_get/', views.hospital_signup_get),
    path('hospital_signup_post/', views.hospital_signup_post),
    path('hospital_viewappointment_get/<id>', views.hospital_viewappointment_get),
    path('hospital_viewdoctor_get/', views.hospital_viewdoctor_get),
    path('hospital_viewprofile_get/', views.hospital_viewprofile_get),
    path('logout_get/', views.logout_get),
    path('approve_hospital/<id>', views.approve_hospital),
    path('rejected_hospital/<id>', views.rejected_hospital),
    path('approve_Insurancecompany/<id>', views.approve_Insurancecompany),
    path('rejected_Insurancecompany/<id>', views.rejected_Insurancecompany),
    path('add_doctor_get/<id>', views.add_doctor_get),
    path('add_doctor_post/', views.add_doctor_post),


    path('hospital_editdoctor/<id>',views.hospital_editdoctor),
    path('hospital_edit_doctor_post/',views.hospital_edit_doctor_post),
    path('hospital_editshedule_post/',views.hospital_editshedule_post),
    path('hospital_delete_doctor/<id>',views.hospital_delete_doctor),
    path('hospital_delete_schedule/<id>',views.hospital_delete_schedule),
    path('hospital_edit_shedule_get/<id>',views.hospital_edit_shedule_get),
    path('hospital_changepassword_post/',views.hospital_changepassword_post),
    path('hospital_approved_appointment_get/<id>',views.hospital_approved_appointment_get),
    path('hospital_reject_appointment_get/<id>',views.hospital_reject_appointment_get),
    path('Insurancecompany_signup_get/', views.Insurancecompany_signup_get),
    path('Insurancecompany_signup_post/', views.Insurancecompany_signup_post),
    path('insurance_home_get/', views.insurance_home_get),
    path('view_policies_get/', views.view_policies_get),
    path('add_policies_post/', views.add_policies_post),
    path('add_policies_get/', views.add_policies_get),
    path('edit_policies_get/<id>', views.edit_policies_get),
    path('edit_policies_post/', views.edit_policies_post),
    path('Insurence_delete_policy/<id>', views.Insurence_delete_policy),
    path('Insurence_changepassword_get/', views.Insurence_changepassword_get),
    path('Insurence_changepassword_post/', views.Insurence_changepassword_post),
    path('policy_request_get/', views.policy_request_get),
    path('Insurance_viewprofile_get/', views.Insurance_viewprofile_get),
    path('Patient_signup_get/', views.Patient_signup_get),
    path('Patient_signup_post/', views.Patient_signup_post),
    path('patient_viewprofile_get/', views.patient_viewprofile_get),
    path('Patient_edit_profile/<id>', views.Patient_edit_profile),

    path('Patient_edit_profile_post/', views.Patient_edit_profile_post),
    path('patient_home/', views.patient_home),
    path('patient_viewhospital_get/', views.patient_viewhospital_get),
    path('patient_viewinsurance_get/', views.patient_viewinsurance_get),
    path('patient_viewinsurance_get/', views.patient_viewinsurance_get),
    path('patient_hospital_viewdoctor_get/<id>/<hid>', views.patient_hospital_viewdoctor_get),
    path('patient_changepassword_post/', views.patient_changepassword_post),
    path('patient_changepassword_get/', views.patient_changepassword_get),
    path('patient_viewschedule_get/<id>', views.patient_viewschedule_get),
    path('user_takeappointment_get/<id>', views.user_takeappointment_get),
    path('patient_viewappointment_get/', views.patient_viewappointment_get),
    path('hospital_add_health_record_get/<pid>/<did>', views.hospital_add_health_record_get),
    path('hospital_add_health_record_post/', views.hospital_add_health_record_post),
    path('Insurence_Edit_profile_get/', views.Insurence_Edit_profile_get),
    path('patient_sent_complaint/', views.patient_sent_complaint),
    path('sent_complaint_post/', views.sent_complaint_post),
    path('patient_view_reply/', views.patient_view_reply),
    path('patient_sent_review/<id>', views.patient_sent_review),
    path('sent_review_post/', views.sent_review_post),
    path('viewreview_get/', views.viewreview_get),
    path('view_health_records/', views.view_health_records),
    path('view_health_records_company/<id>', views.view_health_records_company),
    path('patient_delete_appointment/<id>', views.patient_delete_appointment),
    path('forgot_password/', views.forgot_password),
    path('forgotpassword_post/', views.forgotpassword_post),
    path('hosptal_view_department_get/', views.hosptal_view_department_get),
    path('add_department_get/', views.add_department_get),
    path('add_department_post/', views.add_department_post),
    path('edit_department_post/', views.edit_department_post),
    path('delete_dep/<id>', views.delete_dep),
    path('edit_department_get/<id>', views.edit_department_get),
    path('doctor_profile/<id>', views.doctor_profile),

    path('Insurancecompany_Edit_profile_post/', views.Insurancecompany_Edit_profile_post),
    path('patient_view_departments/<id>', views.patient_view_departments),
    path('patient_view_my_requests/', views.patient_view_my_requests),
    path('patient_view_policy/<id>', views.patient_view_policy),
    path('patient_send_policy_request/<int:policy_id>/', views.patient_send_policy_request, name='patient_send_request'),
    path('patient_view_requests/', views.patient_view_my_requests, name='patient_view_requests'),
    path('insurance_view_requests/', views.insurance_view_requests, name='insurance_view_requests'),
    path('insurance_update_status/<int:request_id>/<str:status>/', views.insurance_update_status,name='insurance_update_status'),

]
