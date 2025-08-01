from external.promo import get_coupon

SERVICE_MAP = {
    "Food": 1,
    "Telco": 2,
    "Insurance": 3,
    "Flight": 9,
}

COUPON_TYPE = 1
PROMO_TYPE = 2

def get_coupon_tool(coupon_id: int, service_type: str):
    """
    Tra cứu thông tin chi tiết của một mã coupon hoặc promo cụ thể.

    Tham số:
    - coupon_id (int): Mã số định danh của coupon cần tra cứu.
    - service_type (str): Loại dịch vụ mà coupon áp dụng, ví dụ: 'Food', 'Flight', 'Insurance', 'Telco'. 
      ⚠️ Bắt buộc phải cung cấp để xác định chính xác nơi áp dụng coupon.

    Lưu ý:
    - Nếu không rõ loại dịch vụ, nên hỏi lại người dùng để tránh tra sai dữ liệu.
    - Coupon có thể không tồn tại hoặc đã hết hạn nếu không tìm thấy.

    Ví dụ sử dụng:
    get_coupon_tool(coupon_id=18304, service_type="Flight")
    """
    service_id = SERVICE_MAP.get(service_type)
    if not service_id:
        raise ValueError(f"Unknown service type: {service_type}")

    return get_coupon(coupon_id, service_id, COUPON_TYPE)

def get_promo_tool(promo_id: int, service_type: str):
    """
    Tra cứu thông tin chi tiết của một mã promo cụ thể.

    Tham số:
    - promo_id (int): Mã số định danh của coupon cần tra cứu.
    - service_type (str): Loại dịch vụ mà coupon áp dụng, ví dụ: 'Food', 'Flight', 'Insurance', 'Telco'.
      ⚠️ Bắt buộc phải cung cấp để xác định chính xác nơi áp dụng coupon.
    - type (str)

    Lưu ý:
    - Nếu không rõ loại dịch vụ, nên hỏi lại người dùng để tránh tra sai dữ liệu.
    - Coupon có thể không tồn tại hoặc đã hết hạn nếu không tìm thấy.

    Ví dụ sử dụng:
    get_promo_tool(promo_id=18304, service_type="Flight")
    """
    service_id = SERVICE_MAP.get(service_type)
    if not service_id:
        raise ValueError(f"Unknown service type: {service_type}")

    return get_coupon(promo_id, service_id, PROMO_TYPE)
