from django.shortcuts import render
from django.http import JsonResponse
import json

def index(request):
    """
    Vista principal que muestra la página de inicio.
    """
    return render(request, 'generator/index.html')

def cv_form(request):
    """
    Vista que muestra el formulario para crear el CV y procesa los datos.
    """
    if request.method == 'POST':
        # Procesar los datos del formulario
        cv_data = {
            'full_name': request.POST.get('full_name'),
            'email': request.POST.get('email'),
            'phone': request.POST.get('phone'),
            'address': request.POST.get('address'),
            'linkedin': request.POST.get('linkedin'),
            'professional_summary': request.POST.get('professional_summary'),
            'experience': request.POST.get('experience'),
            'education': request.POST.get('education'),
            'skills': request.POST.get('skills'),
            'languages': request.POST.get('languages'),
            'certifications': request.POST.get('certifications'),
        }
        
        # Aquí podrías guardar en la base de datos si lo deseas
        # CVData.objects.create(**cv_data)
        
        # Pasar los datos a la plantilla de vista previa
        return render(request, 'generator/cv_preview.html', cv_data)
    
    # Si es una solicitud GET, mostrar el formulario vacío
    return render(request, 'generator/cv_form.html')

def analyze_keywords(request):
    """
    Vista API para analizar palabras clave (se llamará via AJAX).
    """
    if request.method == 'POST':
        data = json.loads(request.body)
        text = data.get('text', '')
        
        # Palabras clave comunes en ATS (puedes expandir esta lista)
        ats_keywords = [
            'liderazgo', 'gestión', 'planificación', 'estrategia', 
            'análisis', 'optimización', 'implementación', 'desarrollo',
            'coordinación', 'seguimiento', 'evaluación', 'presupuesto',
            'python', 'django', 'javascript', 'html', 'css', 'sql',
            'trabajo en equipo', 'comunicación', 'resolución de problemas',
            'adaptabilidad', 'creatividad', 'pensamiento crítico'
        ]
        
        # Encontrar palabras clave presentes en el texto
        found_keywords = []
        for keyword in ats_keywords:
            if keyword.lower() in text.lower():
                found_keywords.append(keyword)
        
        # Calcular puntuación (porcentaje de palabras clave encontradas)
        score = int((len(found_keywords) / len(ats_keywords)) * 100) if ats_keywords else 0
        
        # Sugerencias de mejora
        suggestions = []
        if score < 50:
            suggestions.append("Intenta incluir más palabras clave relevantes para tu industria.")
        if len(text) < 200:
            suggestions.append("Tu texto es bastante breve. Considera añadir más detalles.")
        
        return JsonResponse({
            'score': score,
            'keywords': found_keywords,
            'suggestions': suggestions
        })