class BizOpsCouponConfig(object):
    def __init__(self, data_config):
        self.get_coupon = data_config.get('BIZ_OPS__COUPON__GET_COUPON_DETAIL')
class BizOpsBePromoConfig(object):
    def __init__(self, data_config):
        self.get_coupon = data_config.get('BIZ_OPS__BE_PROMO__GET_COUPON_DETAIL')

class BizOpsConfig(object):
    def __init__(self, data_config):
        token = data_config.get('BIZ_OPS_AUTH_TOKEN_TMP')
        self.host = data_config.get('BIZ_OPS_URL')
        self.base_headers = {
            "accept-language": "en-US,en;q=0.9",
            "authorization": f"{token}",
            "content-type": "application/json"
        }
        # coupon
        self.coupon = BizOpsCouponConfig(data_config)
        # be-promo
        self.be_promo = BizOpsBePromoConfig(data_config)
    