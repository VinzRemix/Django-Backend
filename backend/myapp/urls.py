from django.urls import path
from . import api, views




urlpatterns = [
    
    path('test/', api.test, name="test"),
    path('test_celery/', api.test_celery, name="test_celery"),
    path('test_function/', api.test_function, name="test_function"),


    # path accessibility
    path('create_path_accessibility/', api.create_path_accessibility, name="create_path_accessibility"),
    path('read_path_accessibility/', api.read_path_accessibility, name="read_path_accessibility"),
	path('write_path_accessibility/', api.write_path_accessibility, name="write_path_accessibility"),
    path('delete_path_accessibility/', api.delete_path_accessibility, name="delete_path_accessibility"),


    # CRUD
    path('read_logdata/', api.read_logdata, name="read_logdata"),
	path('write_logdata/', api.write_logdata, name="write_logdata"),
    path('delete_logdata/', api.delete_logdata, name="delete_logdata"),

    path('read_realtime/', api.read_realtime, name="read_realtime"),
	path('write_realtime/', api.write_realtime, name="write_realtime"),
    path('delete_realtime/', api.delete_realtime, name="delete_realtime"),

    path('write_tas/', api.write_tas, name="write_tas"),


    # Generate report
    path('generate_report/', api.generate_report, name="generate_report"),
    path('generate_customized_report/', api.generate_customized_report, name="generate_customized_report"),
    path('generate_utility_report/', api.generate_utility_report, name="generate_utility_report"),
    path('generate_production_monitoring_report/', api.generate_production_monitoring_report, name="generate_production_monitoring_report"),


    # Upload file
    path('upload_file/', views.UploadFileAPI.as_view(), name="upload_file"),
    path('read_file_data/', api.read_file_data, name="read_file_data"),
    path('write_file_data/', api.write_file_data, name="write_file_data"),
    path('delete_file_data/', api.delete_file_data, name="delete_file_data"),


    # Conversion
    path('convert_mht_to_html/', api.convert_mht_to_html, name="convert_mht_to_html"),





    # Data Analysis
    # path('analyze_with_ollama/', api.analyze_with_ollama, name="analyze_with_ollama"),
    path('test_llm/', api.test_llm, name="test_llm"),
]