from django.shortcuts import render, redirect
import math


def home(request):
    return render(request, 'myapp/home.html')


def partner_a(request):

    if request.method == "POST":

        # Store Partner A answers in session
        for i in range(1, 21):
            request.session[f'q{i}'] = int(request.POST.get(f'q{i}', 0))

        return redirect('partner_b')

    return render(request, 'myapp/partner_a.html')


def partner_b(request):

    if request.method == "POST":

        # Collect answers
        a_values = [request.session.get(f'q{i}', 0) for i in range(1, 21)]
        b_values = [int(request.POST.get(f'q{i}', 0)) for i in range(1, 21)]

        compatibility_scores = []
        gaps = []

        for a, b in zip(a_values, b_values):

            diff = abs(a - b)
            value = 5 - diff

            compatibility_scores.append(value)
            gaps.append(diff)

        total_score = sum(compatibility_scores)

        # ---------------------------------------------------
        # DIMENSION GROUPING (FIXED)
        # ---------------------------------------------------

        dimensions = {
            "communication": [0,1,2,3],
            "finance": [4,5,6,7],
            "decision": [8,9,10,11],
            "responsibility": [12,13,14,15],
            "growth": [16,17,18,19]
        }

        dimension_scores = {}

        for dim, indexes in dimensions.items():

            scores = [compatibility_scores[i] for i in indexes]

            # Convert to percentage (0-100)
            avg = (sum(scores) / (len(scores) * 5)) * 100

            dimension_scores[dim] = round(avg,2)

        # ---------------------------------------------------
        # WEIGHTED MULTI CRITERIA MODEL
        # ---------------------------------------------------

        weights = {
            "communication": 0.25,
            "finance": 0.25,
            "decision": 0.20,
            "responsibility": 0.15,
            "growth": 0.15
        }

        weighted_score = 0

        for dim in dimension_scores:
            weighted_score += (dimension_scores[dim]/100) * weights[dim]

        compatibility_percentage = round(weighted_score * 100, 2)

        # ---------------------------------------------------

        if compatibility_percentage >= 75:
            recommendation = "Strong Partnership Compatibility"
        elif compatibility_percentage >= 45:
            recommendation = "Moderate Compatibility – Improvements Recommended"
        else:
            recommendation = "Weak Compatibility – High Risk Partnership"

        high_gaps = []

        for dim, indexes in dimensions.items():

            dim_gaps = [gaps[i] for i in indexes]

            if max(dim_gaps) >= 3:

                if dim == "communication":
                    name = "Communication"

                elif dim == "finance":
                    name = "Finance"

                elif dim == "decision":
                    name = "Decision Making"

                elif dim == "responsibility":
                    name = "Responsibility"

                elif dim == "growth":
                    name = "Growth Strategy"

                high_gaps.append({"category": name})

        suggestions = []

        if dimension_scores["communication"] < 60:
            suggestions.append("Improve communication through weekly meetings")

        if dimension_scores["finance"] < 60:
            suggestions.append("Clarify financial investment expectations")

        if dimension_scores["responsibility"] < 60:
            suggestions.append("Define clear roles and responsibilities")

        if dimension_scores["decision"] < 60:
            suggestions.append("Establish structured decision-making process")

        if dimension_scores["growth"] < 60:
            suggestions.append("Align long-term business vision and strategy")

        risk_input = compatibility_percentage / 100

        risk_probability = 1 / (1 + math.exp(-(5 * (0.5 - risk_input))))

        if risk_probability > 0.6:
            risk_level = "High Risk Partnership"
        elif risk_probability > 0.4:
            risk_level = "Moderate Risk"
        else:
            risk_level = "Low Risk"

        context = {

            "score": total_score,

            "compatibility_percentage": compatibility_percentage,

            "recommendation": recommendation,

            "dimension_scores": dimension_scores,

            "risk_level": risk_level,

            "risk_probability": round(risk_probability * 100, 2),

            "high_gaps": high_gaps,

            "suggestions": suggestions,

            "chart_values": compatibility_scores

        }

        return render(request, 'myapp/dashboard.html', context)

    return render(request, 'myapp/partner_b.html')