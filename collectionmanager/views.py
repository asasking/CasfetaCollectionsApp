from django.shortcuts import render
from .models import(

Collection,
DistrictSettlementAccount,
RegionSettlementAccount,
NationalSettlementAccount,
CustomSettlementAccount,
SubmittedBranchCollection,
SubmittedDistrictCollection,
SubmittedRegionCollection,
SubmittedNationalCollection

)
from core.models import Region, District, CasfetaBranch
# Create your views here.

# a utillity function to breakdown the collection into district, region and national components
def breakdown_15_percent_collection(amount):
    brokenamount = float(amount)/3
    district_amount = brokenamount
    region_amount = brokenamount
    national_amount = brokenamount
    return district_amount, region_amount, national_amount

def crdb_mobile_collection_api(client_phone_number, amount, receiving_crdb_account_number):
    # logic to call the crdb mobile collection api to collect money from the mobile
    # this is a placeholder function and should be replaced with the actual implementation
    return {"status": "success", "transaction_id": "1234567890"}
def host_2_host_transfer_api(sender_account_number, receiver_account_number, amount):
    # logic to call the crdb host to host transfer api to transfer money from one account to another
    # this is a placeholder function and should be replaced with the actual implementation
    return {"status": "success", "transaction_id": "0987654321"}

def pay_15_from_branch(request):
    # logic to pay 15% from branchcollections to district
    if request.method == 'POST':
        # get the collection id and amount from the request
        casfeta_branch_slug = request.POST.get('casfeta_branch_slug')
        client_phone_number = request.POST.get('client_phone_number')
        casfeta_branch = CasfetaBranch.objects.get(slug=casfeta_branch_slug)
        district = casfeta_branch.district
        
        receiving_crdb_account_number = DistrictSettlementAccount.objects.get(district=district).account_number
        region_account_number = RegionSettlementAccount.objects.get(region=district.region).account_number
        national_account_number = NationalSettlementAccount.objects.first().account_number
        amount = request.POST.get('amount')
        collection_timeframe = request.POST.get('collection_timeframe')
        collection = Collection.objects.get(
            collection_type='15%',
            collection_level = 'national',
            is_open=True
        )
        # call the crdb mobile collection api to collect money from the mobile
        deposit = crdb_mobile_collection_api(client_phone_number, amount, receiving_crdb_account_number)
        # breakdown the amount into district, region and national components
        
        
        SubmittedBranchCollection.objects.create(
                collection=collection,
                casfeta_branch=casfeta_branch,
                amount= amount,
                collection_timeframe=collection_timeframe,

                transaction_id=deposit['transaction_id'],
                submission_status = deposit['status']
            )
        district_amount, region_amount, national_amount = breakdown_15_percent_collection(amount)
        
        if deposit['status'] == 'success':
            
            SubmittedDistrictCollection.objects.create(
                    collection=collection,
                    district=district,
                    from_branch=casfeta_branch,
                    amount= district_amount,
                    collection_timeframe=collection_timeframe,
                    transaction_id=region_deposit['transaction_id'],
                    submission_status = deposit['status']
                )
            region_deposit = host_2_host_transfer_api(receiving_crdb_account_number, region_account_number, region_amount)
            
            SubmittedRegionCollection.objects.create(
                collection=collection,
                region=district.region,
                from_district=district,
                amount= region_amount,
                collection_timeframe=collection_timeframe,
                transaction_id=region_deposit['transaction_id'],
                submission_status = region_deposit['status']
            )
            national_deposit = host_2_host_transfer_api(receiving_crdb_account_number, national_account_number, national_amount)
            SubmittedNationalCollection.objects.create(
                collection=collection,
                from_branch=casfeta_branch,
                amount=national_amount,
                collection_timeframe=collection_timeframe,
                transaction_id=national_deposit['transaction_id']
            )

        # the selection of the parameters
        regions = Region.objects.all()
        return render(request, 'pay_15_from_branch.html', {'regions': regions})


        # logic to create a new collection for the district, region and national components
        # logic to update the original collection to mark it as paid