"""Quét vé vào phòng chiếu Lotte Cinema: chặn vé quét hai lần, vé lạ, thống kê khách đã vào."""


def make_show():
    """Có sẵn. Vé của suất chiếu mẫu: mã vé -> ghế, theo thứ tự bán."""
    return {"LT1001": "F07", "LT1002": "F08", "LT1003": "G01", "LT1004": "G02",
            "LT1005": "H10", "LT1006": "H11", "LT1007": "A01", "LT1008": "A02"}


def _normalize_code(code_text):
    """Chuẩn hóa mã vé: bỏ khoảng trắng hai đầu và viết hoa."""
    return code_text.strip().upper()


def scan(tickets, scanned, code_text):
    """Quét một vé; trả ghế. scanned là set mã vé đã quét."""
    ticket_code = _normalize_code(code_text)
    if ticket_code not in tickets:
        raise ValueError(f"Vé không thuộc suất chiếu này: {ticket_code}")
    seat = tickets[ticket_code]
    if ticket_code in scanned:
        raise ValueError(f"Vé {ticket_code} đã quét, ghế {seat}")
    scanned.add(ticket_code)
    return seat


def refund(tickets, scanned, code_text):
    """Hoàn vé chưa quét; trả ghế được trả lại."""
    ticket_code = _normalize_code(code_text)
    if ticket_code not in tickets:
        raise ValueError(f"Vé không thuộc suất chiếu này: {ticket_code}")
    if ticket_code in scanned:
        raise ValueError("Vé đã quét, không hoàn được")
    # Xóa khỏi dict tickets để ghế mở bán lại và các lần quét/hoàn sau báo không thuộc suất
    return tickets.pop(ticket_code)


def arrived_line(tickets, scanned):
    """Dòng "Đã vào k/n khách"."""
    return f"Đã vào {len(scanned)}/{len(tickets)} khách"


def not_arrived(tickets, scanned):
    """List "mã (ghế)" của vé chưa quét, theo thứ tự bán."""
    return [f"{ticket_code} ({seat})" for ticket_code, seat in tickets.items() if ticket_code not in scanned]
