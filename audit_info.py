import re
import scrapy

class InfoAuditSpider(scrapy.Spider):
    name = "info_audit"
    start_urls = ["https://toscrape.com"]

    def parse(self, response):
        teks_halaman = " ".join(response.xpath("//body//text()").getall())
        
        pola_email = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
        daftar_email = list(set(re.findall(pola_email, teks_halaman)))
        
        pola_telepon = r"(?:\+62|62|0)8[1-9][0-9]{6,10}"
        daftar_telepon = list(set(re.findall(pola_telepon, teks_halaman)))
        
        komentar_html = response.xpath("//comment()").getall()
        komentar_bersih = [k.strip() for k in komentar_html if k.strip()]
        
        nama_pengguna = response.css("small.author::text").getall()

        yield {
            "url": response.url,
            "email_ditemukan": daftar_email,
            "telepon_ditemukan": daftar_telepon,
            "komentar_pengembang": komentar_bersih,
            "nama_atau_akun": list(set(nama_pengguna)),
        }
