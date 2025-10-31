from django.http import JsonResponse, HttpResponse, FileResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET, require_POST
from django.core import serializers
from django.utils.timezone import make_aware
from django.apps import apps
from django.db import transaction
from django.db.models import Q
from django.conf import settings
from django.forms.models import model_to_dict

# from rest_framework.decorators import api_view
from knox.models import AuthToken
from knox.settings import CONSTANTS


# from reportlab.pdfgen import canvas
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus.doctemplate import SimpleDocTemplate, Image, Paragraph
from reportlab.platypus import Table, TableStyle
from reportlab.lib.pagesizes import A4, portrait, landscape
from reportlab.lib.units import inch
from reportlab.lib import colors, utils as reportlab_utils

from openpyxl import load_workbook, utils as openpyxl_utils
from openpyxl.styles import Border, Side, PatternFill, Font, GradientFill, Alignment
from openpyxl.chart import Reference, PieChart, PieChart3D, BarChart, BarChart3D, Series
from openpyxl.chart.label import DataLabelList


from datetime import datetime, timedelta, timezone
from itertools import chain, groupby
from io import BytesIO, StringIO
from xlsx2html import xlsx2html, XLSX2HTMLConverter
from tempfile import NamedTemporaryFile
from xhtml2pdf import pisa
from weasyprint import HTML, CSS
# from weasyprint.fonts import FontConfiguration
from pypdf import PdfWriter, PdfReader
from functools import partial, reduce
from pathlib import Path
from bs4 import BeautifulSoup
import operator
import pandas
import base64
import pytz
import re
import email
import requests
# import xlsxwriter
# import json

from project.decorators import *
from project.functions import *
from project.constants import *
from project.tasks import *
from project.custom_messages import *
from project.data_analysis import *

from .models import *





@csrf_exempt
@require_POST
@login_required_api
def read_logdata(request):
    try:

        request_json = json.loads(request.body)
        # print(request_json)

        date_list = read_datetime(request_json["datetime"])
        projectID = request_json.get("projectID")
        parameters = request_json.get("parameters")
        lines = request_json.get("lines")
        assets = request_json.get("assets")
        parameter_prefixes = request_json.get("parameter_prefixes")
        parameter_suffixes = request_json.get("parameter_suffixes")

        excluded_parameters = request_json.get("excluded_parameters")
        excluded_lines = request_json.get("excluded_lines")
        excluded_assets = request_json.get("excluded_assets")
        excluded_parameter_prefixes = request_json.get("excluded_parameter_prefixes")
        excluded_parameter_suffixes = request_json.get("excluded_parameter_suffixes")

        progressive_loading = request_json.get("progressive_loading")
        sorting = request_json.get("sorting")
        downsampling = request_json.get("downsampling")
        summary = request_json.get("summary")
        
        row_filtering = request_json.get("row_filtering")
        row_sorting = request_json.get("row_sorting")
        row_progressive_loading = request_json.get("row_progressive_loading")
        


        # Project-Specific
        pms = request_json.get("pms")



        
        submodel = 'SubLogData'
        result = read_submodel(
            submodel, projectID, lines, assets, date_list,

            parameters=parameters,
            parameter_prefixes=parameter_prefixes,
            parameter_suffixes=parameter_suffixes,
            
            excluded_parameters=excluded_parameters,
            excluded_lines=excluded_lines,
            excluded_assets=excluded_assets,
            excluded_parameter_prefixes=excluded_parameter_prefixes,
            excluded_parameter_suffixes=excluded_parameter_suffixes,
        )

        if result['success'] == True:
            log_qs = result['data']
            log_qs = list(log_qs)
        else:
            detail = f"{result['message']}: {result['detail']}"
            raise Exception(detail)
        


        # Row Filtering + Row Sorting
        if row_progressive_loading == None and (row_filtering != None or row_sorting != None):
            result = filter_and_sort_rows(log_qs, row_filtering, row_sorting)
            if result['success'] == True:
                log_qs = result['data']
                # log_qs = list(log_qs)
            else:
                detail = f"{result['message']}: {result['detail']}"
                raise Exception(detail)
            

        # Row Progressive Loading
        if row_progressive_loading != None:
            result = progressive_load_rows(log_qs, row_progressive_loading, row_filtering, row_sorting)
            if result['success'] == True:
                log_qs = result['data']
                # log_qs = list(log_qs)
            else:
                detail = f"{result['message']}: {result['detail']}"
                raise Exception(detail)
            
        
    
        # Summarized: Daily / Weekly / Monthly / Yearly + Cost Translation(Additional)
        if summary != None:
            period = "daily" if summary.get("period") is None else summary.get("period")
            follow_calendar = False if summary.get("follow_calendar") is None else summary.get("follow_calendar")
            timezone = "UTC" if summary.get("timezone") is None else summary.get("timezone")
            sessions = None if summary.get("sessions") is None else summary.get("sessions")
            cost_translation = False if summary.get("cost_translation") is None else summary.get("cost_translation")
            default_cost_per_unit = "1.00" if summary.get("default_cost_per_unit") is None else summary.get("default_cost_per_unit")
            default_currency_unit = "MYR" if summary.get("default_currency_unit") is None else summary.get("default_currency_unit")
            auto_removal = True if summary.get("auto_removal") is None else summary.get("auto_removal")
            is_daily_only = True if summary.get("is_daily_only") is None else summary.get("is_daily_only")
            excluded_parameters = None if summary.get("excluded_parameters") is None else summary.get("excluded_parameters")
            sum_sessions = False if summary.get("sum_sessions") is None else summary.get("sum_sessions")

            result = summarize_logdata(
                request, request_json, log_qs, date_list, 
                period=period,
                follow_calendar=follow_calendar,
                timezone=timezone,
                sessions=sessions,
                cost_translation=cost_translation,
                default_cost_per_unit=default_cost_per_unit,
                default_currency_unit=default_currency_unit,
                auto_removal=auto_removal,
                is_daily_only=is_daily_only,
                excluded_parameters=excluded_parameters,
                sum_sessions=sum_sessions,
            )
            if result['success'] == True:
                log_qs = result['data']
                log_qs = list(log_qs)
            else:
                detail = f"{result['message']}: {result['detail']}"
                raise Exception(detail)
            
        


        # Project-Specific
        if pms != None:
            calculate_periodic_pms = False if pms.get("calculate_periodic_pms") is None else pms.get("calculate_periodic_pms")
            if calculate_periodic_pms == True:
                if summary != None:
                    period = "daily" if summary.get("period") is None else summary.get("period")
                    follow_calendar = False if summary.get("follow_calendar") is None else summary.get("follow_calendar")
                    timezone = "UTC" if summary.get("timezone") is None else summary.get("timezone")
                    sessions = None if summary.get("sessions") is None else summary.get("sessions")
                    cost_translation = False if summary.get("cost_translation") is None else summary.get("cost_translation")
                    default_cost_per_unit = "1.00" if summary.get("default_cost_per_unit") is None else summary.get("default_cost_per_unit")
                    default_currency_unit = "MYR" if summary.get("default_currency_unit") is None else summary.get("default_currency_unit")
                    auto_removal = True if summary.get("auto_removal") is None else summary.get("auto_removal")
                    is_daily_only = True if summary.get("is_daily_only") is None else summary.get("is_daily_only")
                    excluded_parameters = None if summary.get("excluded_parameters") is None else summary.get("excluded_parameters")
                    sum_sessions = False if summary.get("sum_sessions") is None else summary.get("sum_sessions")


                    result = calculate_periodic_production_monitoring_data(
                        request_json, log_qs,
                        period=period,
                        follow_calendar=follow_calendar,
                        timezone=timezone,
                        sessions=sessions,
                        cost_translation=cost_translation,
                        default_cost_per_unit=default_cost_per_unit,
                        default_currency_unit=default_currency_unit,
                        auto_removal=auto_removal,
                        is_daily_only=is_daily_only,
                        excluded_parameters=excluded_parameters,
                        sum_sessions=sum_sessions,
                    )
                    if result['success'] == True:
                        log_qs = result['data']
                        log_qs = list(log_qs)
                    else:
                        detail = f"{result['message']}: {result['detail']}"
                        raise Exception(detail)
                
                else:
                    raise Exception("Invalid null summary in calculating periodic production monitoring data")

                    
        
        # Sorting
        if row_sorting == None:
            default_sort_fields = ["date_created", "parameter", "last_updated"]
            default_reverse = True
            if sorting != None:
                sort_fields = default_sort_fields if sorting.get("sort_fields") is None else sorting.get("sort_fields")
                reverse = default_reverse if sorting.get("reverse") is None else sorting.get("reverse")
            else:
                sort_fields = default_sort_fields
                reverse = default_reverse
            
            # Sorting + Progressive Loading
            # log_qs = sorted(log_qs, reverse=reverse, key=operator.attrgetter(*sort_fields))
            # log_qs = sorted(log_qs, reverse=reverse, key=lambda obj: tuple(
            #     parse_to_double(getattr(obj, field)) for field in sort_fields
            # ))
            # log_qs = sorted(
            #     log_qs,
            #     reverse=reverse,
            #     key=lambda obj: tuple(
            #         parse_to_double(getattr(obj, field)) if field == "value" else getattr(obj, field)
            #         for field in sort_fields
            #     )
            # )
            log_qs = sorted(
                log_qs,
                reverse=reverse,
                key=partial(get_sorted_key, fields=sort_fields)
            )

        # Progressive Loading
        if progressive_loading != None and len(log_qs) > 0:
            last_pk = progressive_loading.get("last_pk")
            number_of_data = progressive_loading.get("number_of_data")
            if last_pk != None:
                filtered_objs = filter(lambda obj: obj.pk == last_pk, log_qs)
                last_obj = next(filtered_objs, None)
                if last_obj != None:
                    index = log_qs.index(last_obj)
                    log_qs = log_qs[index+1:]
            if number_of_data != None:
                if len(log_qs) > int(number_of_data):
                    log_qs = log_qs[:int(number_of_data)]


        # Downsampling (Decimation Downsampling)
        if downsampling != None:
            number_of_data = downsampling.get("number_of_data")
            if number_of_data != None:
                fields = ["line", "asset", "parameter"]
                # sorted_data = sorted(log_qs, reverse=False, key=operator.attrgetter(*fields, "date_created", "last_updated"))
                sorted_data = sorted(
                    log_qs,
                    reverse=False,
                    key=partial(get_sorted_key, fields=[*fields, "date_created", "last_updated"])
                )
                grouped_data = groupby(sorted_data, key=operator.attrgetter(*fields))
                for i, ((line, asset, parameter), group) in enumerate(grouped_data):
                    grouped_log_qs = list(group)
                    temp = grouped_log_qs
                    length = len(temp)
                    if length > int(number_of_data):
                        slice_step = int(length / int(number_of_data))
                        temp = temp[::slice_step]
                    if i == 0:
                        log_qs = temp
                    else:
                        log_qs = chain(log_qs, temp)
                # log_qs = sorted(log_qs, reverse=reverse, key=lambda obj: tuple(
                #     parse_to_double(getattr(obj, field)) for field in sort_fields
                # ))
                # log_qs = sorted(
                #     log_qs,
                #     reverse=reverse,
                #     key=lambda obj: tuple(
                #         parse_to_double(getattr(obj, field)) if field == "value" else getattr(obj, field)
                #         for field in sort_fields
                #     )
                # )
                log_qs = sorted(
                    log_qs,
                    reverse=reverse,
                    key=partial(get_sorted_key, fields=sort_fields)
                )

        
        # print(log_qs)
        # log_qs = log_qs.order_by("date_created")     
        # log_qs = sorted(log_qs, reverse=True, key=operator.attrgetter("date_created", "parameter", "last_updated"))   
        qs_json = serializers.serialize('json', log_qs, use_natural_foreign_keys=True)
        return JsonResponse({"success": True, "message": "Success in reading log data", "data": json.loads(qs_json)})        

    except Exception as e:
        # print("Error in reading log data: ", e)
        return JsonResponse({"success": False, "message": "Error in reading log data", "detail": str(e)})

