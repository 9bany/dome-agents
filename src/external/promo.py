import requests
from core.config import Config

def get_coupon(coupon_id, service_id, type,  title = None) -> dict: 
    biz_ops_config = Config().biz_ops
    url = biz_ops_config.host + biz_ops_config.coupon.get_coupon

    payload = {
        "coupon_id": coupon_id,
        "service_id": service_id,
        "coupon_type": type,
        "citywide_type": 0,
        "offset": 0,
        "limit": 20,
    }
    if title is not None:
        payload['search_title'] = title

    try:
        response = requests.post(url, headers=biz_ops_config.base_headers, json=payload)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}
