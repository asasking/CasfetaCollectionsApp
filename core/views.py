from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.contrib import messages
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import District, CasfetaBranch, Region
import openpyxl
from openpyxl import load_workbook

@api_view(['GET'])
def get_districts_by_region(request, region_id):
    districts = District.objects.filter(region_id=region_id).values('id', 'name')
    return Response(list(districts))

@api_view(['GET'])
def get_casfeta_branches_by_district(request, district_id):
    branches = CasfetaBranch.objects.filter(district_id=district_id).values('id', 'name')
    return Response(list(branches))


def add_casfeta_branches(request):
    if request.method == 'GET':
        regions = Region.objects.all()
        context = {'regions': regions}
        return render(request, 'core/add_branches.html', context)
    
    elif request.method == 'POST':
        district_id = request.POST.get('district_id')
        excel_file = request.FILES.get('excel_file')
        
        # Validate inputs
        if not district_id or not excel_file:
            messages.error(request, 'District and Excel file are required.')
            return redirect('add_casfeta_branches')
        
        try:
            district = District.objects.get(id=district_id)
        except District.DoesNotExist:
            messages.error(request, 'Selected district does not exist.')
            return redirect('add_casfeta_branches')
        
        try:
            # Load the workbook
            workbook = load_workbook(excel_file)
            worksheet = workbook.active
            
            branches_to_create = []
            errors = []
            
            # Skip header row (row 1), start from row 2
            for row_index, row in enumerate(worksheet.iter_rows(min_row=2, values_only=True), start=2):
                if row[0] is None or str(row[0]).strip() == '':
                    continue
                
                branch_name = str(row[0]).strip()
                
                # Check if branch already exists in this district
                if CasfetaBranch.objects.filter(name=branch_name, district=district).exists():
                    errors.append(f"Row {row_index}: Branch '{branch_name}' already exists in {district.name}")
                    continue
                
                # Create branch object
                branches_to_create.append(
                    CasfetaBranch(name=branch_name, district=district)
                )
            
            if errors:
                for error in errors:
                    messages.warning(request, error)
            
            if branches_to_create:
                CasfetaBranch.objects.bulk_create(branches_to_create)
                messages.success(request, f'Successfully added {len(branches_to_create)} branches to {district.name}.')
            else:
                messages.info(request, 'No new branches to add.')
            
            return redirect('add_casfeta_branches')
        
        except Exception as e:
            messages.error(request, f'Error processing Excel file: {str(e)}')
            return redirect('add_casfeta_branches')
