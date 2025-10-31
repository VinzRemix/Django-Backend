from django.contrib import admin
from django.apps import apps

 
 
# Register your models here.
models = apps.get_models()

for model in models:
    try:
        # print(model)
        admin.site.register(model)
    except Exception as e:
        # print('--------------------------------------------------------------------------------------------------------')
        # print(e)
        # print('--------------------------------------------------------------------------------------------------------\n')
        pass

# models = apps.get_app_config('django_celery_results').get_models()
# for model in models:
#     admin.site.unregister(model)


# models = apps.get_app_config('django_celery_beat').get_models()
# for model in models:
#     admin.site.unregister(model)