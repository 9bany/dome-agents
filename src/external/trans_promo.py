import requests
from core.config import Config
def get_trans_promo(promo_id) -> dict: 
    biz_ops_config = Config().biz_ops
    url = biz_ops_config.host + biz_ops_config.be_promo.get_coupon

    params = {
        "city_id": 189,
        "page": 1,
        "status": 1,
        "items_per_page": 20,
        "term": promo_id
    }

    try:
        response = requests.get(url, headers=biz_ops_config.base_headers, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}
