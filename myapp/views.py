
from django.shortcuts import render
from .ml_model import predict  # import the model's predict function

def fare_prediction_view(request):
    if request.method == 'POST':
        try:
            # Extract features from the form
            features = [
                float(request.POST.get('car_condition')),
                float(request.POST.get('weather')),
                float(request.POST.get('traffic_condition')),
                float(request.POST.get('pickup_longitude')),
                float(request.POST.get('pickup_latitude')),
                float(request.POST.get('dropoff_longitude')),
                float(request.POST.get('dropoff_latitude')),
                int(request.POST.get('passenger_count')),
                int(request.POST.get('hour')),
                int(request.POST.get('day')),
                int(request.POST.get('month')),
                int(request.POST.get('weekday')),
                int(request.POST.get('year')),
                float(request.POST.get('jfk_dist')),
                float(request.POST.get('ewr_dist')),
                float(request.POST.get('lga_dist')),
                float(request.POST.get('sol_dist')),
                float(request.POST.get('nyc_dist')),
                float(request.POST.get('distance')),
                float(request.POST.get('bearing')),
            ]
        except Exception as e:
            return render(request, 'prediction.html', {'error': f'Invalid input: {e}'})

        # Make prediction
        prediction = predict([features])[0]

        return render(request, 'prediction.html', {'prediction': prediction})

    return render(request, 'prediction.html')