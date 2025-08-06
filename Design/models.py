from django.db import models
from django.core.validators import RegexValidator, MaxValueValidator, MinValueValidator
import datetime
# Create your models here.
class CityMst(models.Model):
    CityName = models.CharField(max_length=40)

    def __str__(self):
        return self.CityName   

    class Meta:
        ordering = ["CityName"]

class AreaMst(models.Model):
    AreaName =models.CharField(max_length=50)
    CityName = models.ForeignKey(CityMst, on_delete=models.CASCADE)

    def __str__(self):
        return self.AreaName   

    class Meta:
        ordering = ["AreaName"]



class DiseasesMST(models.Model):
    DiseaseName = models.CharField(max_length=40)

    def __str__(self):
        return self.DiseaseName   

    class Meta:
        ordering = ["DiseaseName"]

class SpecialityMST(models.Model):
    SpecialityName = models.CharField(max_length=40)

    def __str__(self):
        return self.SpecialityName   

    class Meta:
        ordering = ["SpecialityName"]

class HospitalInfo(models.Model):
    HospitalName = models.CharField(max_length=40) 
    EmailId = models.EmailField(max_length=25)
    ContactNo =models.CharField(max_length=50)
    AreaName = models.ForeignKey(AreaMst, on_delete=models.CASCADE)
    UserName =models.CharField(max_length=50)
    Password =models.CharField(max_length=50)

    def __str__(self):
        return self.HospitalName   

    class Meta:
        ordering = ["HospitalName"]

class AdminMst(models.Model):
    UserName =models.CharField(max_length=50) 
    Password =models.CharField(max_length=50)
     
    
class HospitalEmployeeMst(models.Model):
    EmployeeName =models.CharField(max_length=60)
    ContactNo =models.CharField(max_length=50)
    EmailId =models.CharField(max_length=60)
    UserName =models.CharField(max_length=50)
    Password =models.CharField(max_length=50)
    HospitalName = models.ForeignKey(HospitalInfo, on_delete=models.CASCADE)
#    Status = models.CharField(max_length=30, default='Confirm', editable=True)

     
class DoctorInfo(models.Model):
    DoctorName =models.CharField(max_length=50)
    SpecialityName = models.ForeignKey(SpecialityMST, on_delete=models.CASCADE)
    EmailId = models.CharField(max_length=60)
    UserName =models.CharField(max_length=50)
    Password =models.CharField(max_length=50)
    HospitalName = models.ForeignKey(HospitalInfo, on_delete=models.CASCADE)

    def __str__(self):
        return self.DoctorName
    
    class Meta:
        ordering = ["DoctorName"]

    
class PatientInfo(models.Model):
    PatientName =models.CharField(max_length=50)
    Address =models.CharField(max_length=60)
    CityName = models.ForeignKey(CityMst, on_delete=models.CASCADE)
    ContactNo = models.CharField(max_length=11, validators=[RegexValidator(r'^[0-9]*$',  message="Only Numeric Value Allowed")])
    EmailId = models.CharField(max_length=60)
    UserName =models.CharField(max_length=50)
    Password =models.CharField(max_length=50)

    def __str__(self):
        return self.PatientName

    class Meta:
        ordering = ["PatientName"]


class CaseInfo(models.Model):
    CaseNo =models.CharField(max_length=50)
    Date = models.DateField(default=datetime.date.today(), editable=False)
    PatientName = models.ForeignKey(PatientInfo, on_delete=models.CASCADE)
    HospitalName = models.ForeignKey(HospitalInfo, on_delete=models.CASCADE)
    DiseasesDecription =models.CharField(max_length=50)
    DoctorName = models.ForeignKey(DoctorInfo, on_delete=models.CASCADE)
    Prescription =models.CharField(max_length=50)
    Description =models.CharField(max_length=40)
   

    
class CasedetailMst(models.Model):
    Prescription =models.CharField(max_length=50)
    Description =models.CharField(max_length=40)
    CaseNo = models.ForeignKey(CaseInfo, on_delete=models.CASCADE)
    
class LabEmployeeMst(models.Model):
    EmployeeName =models.CharField(max_length=50)
    LabName =models.CharField(max_length=50)
    ContactNo =models.CharField(max_length=40)
    EmailId = models.CharField(max_length=60)
    UserName =models.CharField(max_length=50)
    Password =models.CharField(max_length=50)

    def __str__(self):
        return self.LabName
    
    class Meta:
        ordering = ["LabName"]

 
class ReportTypeInfo(models.Model):
    ReportType = models.CharField(max_length=40)

    def __str__(self):
        return self.ReportType

    class Meta:
        ordering = ["ReportType"]

class LabReportMst(models.Model):
    RDate = models.DateField(default=datetime.date.today(), editable=False)
    PatientName = models.ForeignKey(PatientInfo, on_delete=models.CASCADE)
    ReportType = models.ForeignKey(ReportTypeInfo, on_delete=models.CASCADE)
    ReportDescription = models.CharField(max_length=150)
    ReprotFile = models.FileField()
    LabName = models.ForeignKey(LabEmployeeMst, on_delete=models.CASCADE)
    DoctorName = models.ForeignKey(DoctorInfo, on_delete=models.CASCADE)
    Remarks = models.CharField(max_length=50)
    

