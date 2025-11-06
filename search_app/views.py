import requests
import os
from django.shortcuts import render
from .forms import SearchForm
from dotenv import load_dotenv

# Carregar variáveis do .env
load_dotenv()
API_KEY = os.getenv('SERPAPI_KEY')

def search_products(request):
    form = SearchForm(request.GET or None)
    products = []

    if form.is_valid():
        query = form.cleaned_data['query']

        if not API_KEY:
            print("⚠️ Erro: SERPAPI_KEY não encontrada no .env")
        else:
            params = {
                "engine": "google",
                "q": f"site:olx.com.br {query}",
                "api_key": API_KEY
            }

            try:
                response = requests.get("https://serpapi.com/search.json", params=params)
                response.raise_for_status()
                data = response.json()

                for result in data.get("organic_results", []):
                    products.append({
                        "title": result.get("title"),
                        "link": result.get("link"),
                        "snippet": result.get("snippet", ""),
                        "image": result.get("thumbnail", None)
                    })

                print(f"✅ Total de produtos encontrados: {len(products)}")

            except Exception as e:
                print(f"❌ Erro ao buscar dados: {e}")

    return render(request, 'search_app/results.html', {
        'form': form,
        'products': products,
    })
