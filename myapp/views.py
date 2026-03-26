from django.shortcuts import render

def calculator_view(request):
    result = None
    num1 = num2 = operation = None
    error_message = ""

    if request.method == 'POST':
        try:
            num1 = float(request.POST.get('num1', 0))
            num2 = float(request.POST.get('num2', 0))
            operation = request.POST.get('operation')

            if operation == 'add':
                result = num1 + num2
            elif operation == 'subtract':
                result = num1 - num2
            elif operation == 'multiply':
                result = num1 * num2
            elif operation == 'divide':
                if num2 != 0:
                    result = num1 / num2
                else:
                    error_message = "❌ Cannot divide by zero!"
            else:
                error_message = "❌ Invalid operation selected!"
        except ValueError:
            error_message = "⚠️ Please enter valid numbers."

    context = {
        'result': result,
        'num1': num1,
        'num2': num2,
        'operation': operation,
        'error_message': error_message
    }
    return render(request, 'index.html', context)
