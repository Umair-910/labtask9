
# University Fee Voucher System
# Refactored Code

# Named constants
SCHOLARSHIP_LIMIT = 50000
SCHOLARSHIP_PERCENTAGE = 10


# Calculate the total semester fee
def calculate_total_fee(number_of_courses, fee_per_course):
    total_fee = number_of_courses * fee_per_course
    return total_fee


# Calculate scholarship based on total fee
def calculate_scholarship(total_fee):
    if total_fee > SCHOLARSHIP_LIMIT:
        scholarship = total_fee * SCHOLARSHIP_PERCENTAGE / 100
    else:
        scholarship = 0

    return scholarship


# Display the complete fee voucher
def display_fee_voucher(student_name, number_of_courses, fee_per_course):

    # Calculate total fee
    total_fee = calculate_total_fee(
        number_of_courses, fee_per_course
    )

    # Calculate scholarship
    scholarship = calculate_scholarship(total_fee)

    # Calculate final fee after scholarship
    final_fee = total_fee - scholarship

    # Display student fee details
    print(
        student_name,
        number_of_courses,
        fee_per_course,
        total_fee,
        scholarship,
        final_fee
    )


# Display fee vouchers for all three students
display_fee_voucher("Ali", 4, 15000)
display_fee_voucher("Sara", 3, 18000)
display_fee_voucher("Omar", 2, 12000)
