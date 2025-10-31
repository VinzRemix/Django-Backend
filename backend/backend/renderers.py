from rest_framework.renderers import JSONRenderer



class ViewResponseRenderer(JSONRenderer):

    def render(self, response, accepted_media_type=None, renderer_context=None):
        try:
            # raise Exception('skip render')
            rendered_response = {}
            rendered_response["success"] = response.get("success")
            rendered_response["message"] = response.get("message")
            rendered_response["data"] = response.get("data")
            rendered_response["detail"] = response.get("detail")
            
            detail = {}
            if rendered_response["detail"] != None:
                detail["detail"] = rendered_response["detail"]
            key_ignore_list = ["success", "message", "data", "detail"]
            for key, value in response.items():
                if key not in key_ignore_list: 
                    detail[key] = value
            if (rendered_response["detail"] != None and len(detail) > 1) or (rendered_response["detail"] == None and len(detail) > 0):
                rendered_response["detail"] = detail
                 
            status_code = renderer_context["response"].status_code
            if rendered_response["success"] == None:
                if not str(status_code).startswith('2'):
                    rendered_response["success"] = False
                else:
                    rendered_response["success"] = True
            
            if rendered_response["message"] == None:
                if rendered_response["success"] == True:
                    rendered_response["message"] = "Success in making request to " + str(renderer_context["request"].build_absolute_uri())
                else:
                    rendered_response["message"] = "Error in making request to " + str(renderer_context["request"].build_absolute_uri())
            
            non_compulsory_keys = ["data", "detail"]
            for key in non_compulsory_keys: 
                if rendered_response[key] == None:
                    rendered_response.pop(key, None)
        
        except Exception as e:
            # print("Error in rendering view response: ", e)
            rendered_response = response

        return super(ViewResponseRenderer, self).render(rendered_response, accepted_media_type, renderer_context)