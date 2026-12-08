
from django.shortcuts import render, redirect, get_object_or_404
from .models import Patient


# HOME PAGE
def home(request):
    return render(request, 'patients/home.html')


# ADD NEW PATIENT
def add_patient(request):
    if request.method == 'POST':
        name = request.POST['name']
        patient_id = request.POST['patient_id']
        disease = request.POST['disease']
        phone = request.POST['phone']

        Patient.objects.create(
            name=name,
            patient_id=patient_id,
            disease=disease,
            phone=phone
        )

        return redirect('view_patients')

    return render(request, 'patients/add_patient.html')


# VIEW ALL PATIENTS
def view_patients(request):
    patients = Patient.objects.all()

    return render(
        request,
        'patients/patient_list.html',
        {'patients': patients}
    )


# EDIT PATIENT
def edit_patient(request, id):
    patient = get_object_or_404(Patient, id=id)

    if request.method == 'POST':
        patient.name = request.POST['name']
        patient.patient_id = request.POST['patient_id']
        patient.disease = request.POST['disease']
        patient.phone = request.POST['phone']

        patient.save()

        return redirect('view_patients')

    return render(
        request,
        'patients/edit_patient.html',
        {'patient': patient}
    )


# DELETE PATIENT
def delete_patient(request, id):
    patient = get_object_or_404(Patient, id=id)

    if request.method == 'POST':
        patient.delete()

    return redirect('view_patients')
