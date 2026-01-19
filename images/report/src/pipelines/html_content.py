from html import escape

html_template = """<table cellpadding="0" cellspacing="0" border="0" style="font-family: Arial, sans-serif; width: 100%; margin-bottom: 24px;">
  <tr>
    <!-- COLUNA DA IMAGEM -->
    <td width="120" valign="top" style="padding: 0;">

      <a href="{url}" target="_blank" style="text-decoration:none; border:0; display:block;">
        <img src="{image_url}" alt="{name}"
             width="120"
             style="display:block; border:0; border-radius:12px;">
      </a>

    </td>

    <!-- COLUNA TEXTO -->
    <td valign="top" style="padding-left: 12px;">

      <!-- ORIGIN -->
      <div style="margin-bottom: 4px;">
        <span style="
          font-size: 11px;
          font-weight: bold;
          background: #eee;
          padding: 2px 6px;
          border-radius: 6px;
        ">
          {origin}
        </span>
      </div>

      <!-- PREÇO -->
      <div style="font-weight: bold; font-size: 18px; color: #000; margin-bottom: 2px;">
        {price_str}
      </div>

      <!-- NOME -->
      <div style="font-size: 14px; color: #000; margin-bottom: 6px;">
        {name}
      </div>

      <!-- BRAND • SIZE • FAVORITES -->
      <div style="font-size: 12px; color: #555;">
        {brand} &nbsp;&bull;&nbsp; {size} &nbsp;&bull;&nbsp; {favorites}
      </div>

    </td>
  </tr>
</table>"""

def get_product_card(product: dict) -> str:

    name = escape(str(product.get("name", "")))
    brand = escape(str(product.get("brand", "")))
    size = escape(str(product.get("size", "")))
    price = product.get("price", "")
    favorites = product.get("favorites_count", 0)
    image_url = escape(str(product.get("image_url", "")))
    origin = escape(product['origin'])
    url = escape(str(product.get("url", "")))
    
    price_str = f"R$ {price}"
    fav_label = (
        f"{favorites} favorite"
        if favorites == 1
        else f"{favorites} favorites"
    )

    html_content = html_template.format(
        name=name,
        price_str=price_str,
        brand=brand,
        size=size,
        favorites=fav_label,
        image_url=image_url,
        origin=origin,
        url=url,
    )

    return html_content

def get_html_content(product_lists: list[tuple]):
    html_content = ''
    for name, products in product_lists:
        html_content += f'<h2>{name}</h2>'

        if not products:
            html_content += "<i>Sem ocorrência</i>"
            continue

        for product in products:
            html_content += get_product_card(product)
    
    return html_content
