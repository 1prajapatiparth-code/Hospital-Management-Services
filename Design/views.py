from django.shortcuts import render, redirect
##
import mysql
import mysql.connector
from django.template import loader
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.db.models import Q, F
# Create your views here.
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate
from django.contrib import messages    
from django.core.exceptions import ValidationError
import datetime
from django.views.decorators.cache import cache_control
from django.contrib.auth.decorators import login_required
##
from . models import CityMst,DiseasesMST,SpecialityMST,HospitalInfo,AdminMst,AreaMst,HospitalEmployeeMst,DoctorInfo,PatientInfo,CaseInfo,CasedetailMst,LabEmployeeMst, LabReportMst, ReportTypeInfo
from . forms import CityForm,DiseaseForm,SpecialityForm,HospitalForm,AdminForm,AreaForm,HospitalEmployeeForm,DoctorInfoForm,PatientInfoForm,CaseInfoForm,CasedetailForm,LabEmployeeForm, LabReportForm, ReportTypeForm


def IndexView(request):# INSERT METHOD
       return render(request,"index.html")

@cache_control(no_cache=True, must_revalidate=True,no_store=True)

def CityTrans(request, id=0):
    if request.method=="GET" :
        if (id==0):
            form = CityForm()
        else:
            cid = CityMst.objects.get(pk=id)
            form = CityForm(instance=cid)
        return render(request,"Admin/CityForm.html",{'form': form})
    else :
        if (id==0):
            form= CityForm(request.POST)
        else :
            cid = CityMst.objects.get(pk=id)
            form = CityForm(request.POST, instance=cid) 
            if form.is_valid():
                form.save()
            return redirect('CityTrans')

def CityList(request):
    context = {'CityList': CityMst.objects.all()}
    return render(request, 'Admin/CityList.html', context)

def CityDelete(request, id):
    cid = CityMst.objects.get(pk=id)
    cid.delete()

    return redirect('CityTrans')

def AreaTrans(request):
    form = AreaForm(request.POST)
    if(form.is_valid()):
        form.save()
    return render(request,"Admin/AreaForm.html",{"form":form})

def DiseasesTrans(request):# INSERT METHOD
    form = DiseaseForm(request.POST)
    if (form.is_valid()):
        form.save()
    return render(request,"Admin/DiseasesForm.html", {"form":form})

def SpecialityTrans(request):# INSERT METHOD
    form = SpecialityForm(request.POST)
    if (form.is_valid()):
        form.save()
    return render(request,"Admin/SpecialityForm.html", {"form":form})

def HospitalTrans(request):# INSERT METHOD
    form = HospitalForm(request.POST)
    if (form.is_valid()):
        form.save()
    
    return render(request,"Admin/HospitalForm.html", {"form":form})

def AdminTrans(request):
    form = AdminForm(request.POST)
    if(form.is_valid()):
        form.save()

    return render(request,"AdminForm.html",{"form":form})

def HospitalEmployeeTrans(request):
    form = HospitalEmployeeForm(request.POST)
    if(form.is_valid()):
        form.save()
    return render(request,"HospitalEmployeeForm.html",{"form":form})

def HospitalEmployeeTrans(request, id=0):
    if request.method == "GET":
        if (id == 0):
            form = HospitalEmployeeForm()
        else:
            Userid = HospitalEmployeeMst.objects.get(pk=id)
            form = HospitalEmployeeForm(instance=Userid)
        return render(request, "HospitalEmployeeForm.html", {'form': form})
    else:
        if (id == 0):
            form = HospitalEmployeeForm(request.POST)
        else:
            Userid = HospitalEmployeeMst.objects.get(pk=id)
            form = HospitalEmployeeForm(request.POST, instance=Userid)
        if (form.is_valid()):
            ContactNo = form.cleaned_data['ContactNo']
            if len(ContactNo)< 10 or len(ContactNo) > 10:
                return render(request,"msg3.html" )
#       return HttpResponse('Form saved')
            form.save()
        return redirect('HospitalEmployeeTrans')

def userlist(request):
    context = {'userlist': HospitalEmployeeMst.objects.all()}
    return render(request, 'EmployeeList.html', context)

def userlistupdate(request):
    context = {'userlistupdate': HospitalEmployeeMst.objects.all()}
    return render(request, 'UpdateEmployeeList.html', context)

def DoctorInfoTrans(request):
    form = DoctorInfoForm(request.POST)
    if(form.is_valid()):
        form.save()

    return render(request,"Hospital/DoctorInfoForm.html",{"form":form})

def PatientInfoTrans(request):
    form = PatientInfoForm(request.POST)
    if(form.is_valid()):
        ContactNo = form.cleaned_data['ContactNo']
        if len(ContactNo)< 10 or len(ContactNo) > 10:
            return render(request,"msg2.html" )
#        return HttpResponse('Form saved')
        form.save()

    return render(request,"PatientInfoForm.html",{"form":form})

def CaseInfoTrans(request):
    form = CaseInfoForm(request.POST)
    if(form.is_valid()):
        form.save()

    return render(request,"Hospital/CaseInfoForm.html",{"form":form})

def CaseDetailTrans(request):
    form = CasedetailForm(request.POST)
    if(form.is_valid()):
        form.save()
 
    return render(request,"CasedetailForm.html",{"form":form})

def LabEmployeeTrans(request):
    form = LabEmployeeForm(request.POST)
    if(form.is_valid()):
        form.save()

    return render(request,"LabEmployeeForm.html",{"form":form})

def LabReportTrans(request):
    form = LabReportForm(request.POST)
    if(form.is_valid()):
        form.save()

    return render(request,"LabEmployee/LabReportForm.html",{"form":form})

#-----------------
'''
def LoginForm(request):
    return render(request, 'LoginForm.html')
'''

def forgotpassword(request):
    Username = request.POST['Username']
    Email = request.POST['Emailid']


def Login(request):
    flag = 0
    if (request.method == 'POST' and flag == 0):
#        form = AuthenticationForm()
        Uname = request.POST['username']
        Pword = request.POST['password']
        UserType = request.POST['Emp']
        #x = loginfun(Username, Password)
        #y = loginfun1(Username, Password)
        #z = loginfun2(Username, Password)
        
        if (Uname == 'Admin' and Pword == 'Admin' and UserType=='Admin'):
            request.session['admin'] = Uname
            flag = 1
            
            return redirect('Admindashboard')
        elif (flag == 0 and UserType=='Emp' and (HospitalEmployeeMst.objects.filter(Q(UserName=Uname) & Q(Password=Pword)).exists())):
            
                request.session['Emp'] = Uname
                flag = 1
                return redirect('Emppanelview')
             
        
        elif (flag == 0 and UserType=='Patient'and (PatientInfo.objects.filter(Q(UserName=Uname) & Q(Password=Pword)).exists())):
            flag = 1
            request.session['Patient'] = Uname
            request.session['Name']=Uname
             
            return redirect('Patientdasboard')

        elif (flag == 0 and UserType=='Doctor' and (DoctorInfo.objects.filter(Q(UserName=Uname) & Q(Password=Pword)).exists())):

            request.session['Doctor'] = Uname
            flag = 1
            return redirect('DoctorDashBoard')
        elif (flag == 0 and UserType=='LabEmployee' and (LabEmployeeMst.objects.filter(Q(UserName=Uname) & Q(Password=Pword)).exists())):
            request.session['LabEmployee'] = Uname
            flag = 1
            return redirect('LabDashBoard')
        else:
            form = AuthenticationForm()
            return render(request, 'login.html', {'form': form})
    else:
        form = AuthenticationForm()
        return render(request, 'login.html', {'form': form})


def Logout(request):
    # Delete the session variable for the user
    if 'admin' in request.session:
        del request.session['admin']
    # Redirect to the login page
        return redirect("Admindashboard")

    if 'LabEmployee' in request.session:
        del request.session['LabEmployee']
        return redirect("Login" )
    
    if 'Emp' in request.session:
        del request.session['Emp']
        return redirect("Login" )
    # Redirect to the login page
    #   return render(request,"msg.html" )
 
    if 'Patient' in request.session:
        del request.session['Patient']
        return redirect("Login" )
    # Redirect to the login page
    #    return render(request,"msg.html" )
 
 
    if 'Doctor' in request.session:
        del request.session['Doctor']
        return redirect("Login" )
    # Redirect to the login page
    #    return render(request,"msg.html" )


    return redirect('Login')

def fpw(request):
    return render(request, 'fpw.html')

def forgotpassword(request):
    Username = request.POST['Username']
    Email = request.POST['Emailid']
    UserType = request.POST['Emp']
    if(UserType=="Emp"):
        mydata = HospitalEmployeeMst.objects.filter(Q(UserName=Username) & Q(EmailId=Email))
        template = loader.get_template('forgotpassword.html')
        context = {'user': mydata, }
        return HttpResponse(template.render(context, request))

    if(UserType=="Patient"):
        mydata = PatientInfo.objects.filter(Q(UserName=Username) & Q(EmailId=Email))
        template = loader.get_template('forgotpassword.html')
        context = {'user': mydata, }
        return HttpResponse(template.render(context, request))

    if(UserType=="Doctor"):
        mydata = DoctorInfo.objects.filter(Q(UserName=Username) & Q(EmailId=Email))
        template = loader.get_template('forgotpassword.html')
        context = {'user': mydata, }
        return HttpResponse(template.render(context, request))

@cache_control(no_cache=True, must_revalidate=True,no_store=True)
def Admindashboard(request):
    if ( 'admin' not in request.session):
        return redirect("Login")
    else:
        return render(request, 'Admin/admindashboard.html')

@cache_control(no_cache=True, must_revalidate=True,no_store=True)
def LabDashBoard(request):
    if ( 'LabEmployee' not in request.session):
        return redirect("Login")
    else:
        return render(request, 'LabEmployee/labdashboard.html')

@cache_control(no_cache=True, must_revalidate=True,no_store=True)
def Emppanelview(request):
    if ( 'Emp' not in request.session):
        return redirect("Login")
    else:
        return render(request, 'Hospital/EmployeeDashboard.html')

@cache_control(no_cache=True, must_revalidate=True,no_store=True)
def Patientdasboard(request):
    if ( 'Patient' not in request.session):
        return redirect("Login")
    else:
        return render(request, 'Patient/PatientDashBoard.html')

@cache_control(no_cache=True, must_revalidate=True,no_store=True)
def DoctorDashBoard(request):
    if ( 'Doctor' not in request.session):
        return redirect("Login")
    else:
        return render(request, 'Doctor/DoctorDashBoard.html')

def PCPW(request):
    return render(request, 'Patient/ChangePassword.html')

def PChangePassword(request):
    Username = request.POST['Username']
    Opw = request.POST['Oldpassword']
    Npw = request.POST['Newpassword']

    db = mysql.connector.connect(host="localhost", user="root", password="Umesh123@", database="projectdb1", port="3306")
    cursor = db.cursor()
    cursor.execute("Update design_patientinfo set Password='"+Npw+"' where Username='"+Username+"' and Password='"+Opw+"'")
    db.commit()
    return render(request,"msg1.html" )


'''
def HCPW(request):
    return render(request, 'Hospital/HChangePassword.html')
'''


def HChangePassword(request):
    if(request.method=="POST"):
        Username = request.POST['Username']
        Opw = request.POST['Oldpassword']
        Npw = request.POST['Newpassword']
        Cpw = request.POST['Confirmpassword']
        if(Npw==Cpw):
            if (HospitalEmployeeMst.objects.filter(Q(UserName=Username) & Q(Password=Opw)).exists()):
                member = HospitalEmployeeMst.objects.get(UserName=Username)
                member.Password = Npw
                member.save()
                msg="Update Successfully"
                context = {"msg":msg}
                return render(request, 'Hospital/HChangePassword.html', context)

            else:
                msg="Invalid Information"
                context = {"msg":msg}
                return render(request, 'Hospital/HChangePassword.html', context)
        else:

            msg="New and Confirmpassword Not Matched"
            context = {"msg":msg}
            return render(request, 'Hospital/HChangePassword.html', context)
    else:
        return render(request, 'Hospital/HChangePassword.html')
    return render(request, 'Hospital/HChangePassword.html')

def LChangePassword(request):
    if(request.method=='POST'):
        Username = request.POST['Username']
        Opw = request.POST['Oldpassword']
        Npw = request.POST['Newpassword']

        db = mysql.connector.connect(host="localhost", user="root", password="Umesh123@", database="projectdb1", port="3306")
        cursor = db.cursor()
        cursor.execute("Update design_labemployeemst set Password='"+Npw+"' where Username='"+Username+"' and Password='"+Opw+"'")
        db.commit()
        return render(request,"msg1.html" )
    else:
        return render(request, "LabEmployee/ChangePassword.html")

def DCPW(request):
    return render(request, 'Doctor/ChangePassword.html')

def DChangePassword(request):
    Username = request.POST['Username']
    Opw = request.POST['Oldpassword']
    Npw = request.POST['Newpassword']

    db = mysql.connector.connect(host="localhost", user="root", password="Umesh123@", database="projectdb1", port="3306")
    cursor = db.cursor()
    cursor.execute("Update design_doctorinfo set Password='"+Npw+"' where Username='"+Username+"' and Password='"+Opw+"'")
    db.commit()
    return render(request,"msg1.html" )

#    return render(request, 'Patient/ChangePassword.html')
    

'''
    
    mydata = HospitalEmployeeMst.objects.filter(Q(UserName=Username) & Q(EmailId=Email))
    template = loader.get_template('forgotpassword.html')
    context = {'user': mydata, }
    return HttpResponse(template.render(context, request))
'''
'''
def CaseInfoView(request):
    context = {'CaseInfoView': CaseInfo.objects.all()}
    return render(request, 'Patient/CaseInfo.html', context)
'''
def CaseInfoViewDate(request):
    return render(request, 'Patient/CaseInfoViewData.html')


def CaseInfoView(request):
    CDate = (request.POST['ReportDate'])
    #CDate = CDate.strftime("%y-%b-%d")
    context = {'CaseInfoView': CaseInfo.objects.filter(Q(Date=CDate))}
    return render(request, 'Patient/CaseInfo.html', context)
 

def DCaseInfoView(request):
    CDate = datetime.date.today()
    CDate = CDate.strftime("%Y-%m-%d")
    context = {'CaseInfoView': CaseInfo.objects.filter(Q(Date=CDate))}
    return render(request, 'Doctor/CaseInfo.html', context)

def PatientNameView(request):
    context = {'PatientDDL': PatientInfo.objects.all()}
    return render(request, 'Doctor/PatientNameView.html', context)

def PatientViewCaseInfo(request, id=0):
    context = {'PatientDDL1': CaseInfo.objects.filter(Q(PatientName_id=id))}
    return render(request, 'Doctor/PCaseInfo.html', context)

def ReprotTypeTrans(request):# INSERT METHOD
    form = ReportTypeForm(request.POST) 
    if (form.is_valid()):
        form.save()
    
    return render(request,"Admin/ReportTypeForm.html", {"form":form})

def ReportTypeList(request):
    context = {'ReportTypeList': ReportTypeInfo.objects.all()}
    return render(request, 'Admin/ReportTypeList.html', context)


def LabEmployeeTrans(request):# INSERT METHOD
    form = LabEmployeeForm(request.POST) 
    if (form.is_valid()):
        form.save()
    
    return render(request,"LabEmployeeForm.html", {"form":form})

def LabReprotTrans(request):# INSERT METHOD
    form = LabReportForm(request.POST,request.FILES) 
    if(form.is_valid()):
        form.save()
    
    return render(request,"LabEmployee/LabReportForm.html", {"form":form})

def ReportView(request):
    context = {'ReportView': LabEmployeeMst.objects.filter(Q(UserName=request.session['Patient']))}
    return render(request, 'Patient/ReportView.html', context)


'''
def CityTrans(request):# INSERT METHOD
    form = CityForm(request.POST) 
    if (form.is_valid()):
        form.save()
    
    return render(request,"Admin/CityForm.html", {"form":form})
'''

def SearchResultsView(request):
    if(request.method=='POST'):
        un = request.POS['username']
        emailid = request.POST['emailid']
        if((HospitalEmployeeMst.objects.filter(Q(UserName=un) & Q(EmailId=emailid))).exists()):
                member = HospitalEmployeeMst.objects.get(UserName=un)
                password = member.Password
                context = {"msg":password}
                return render(request, 'Hospital/HChangePassword.html', context)



