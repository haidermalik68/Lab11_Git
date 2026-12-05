student_name = input("Enter your name: ")
student_email = input("Enter you email")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))

average_size_gb = average_size_mb / 1024
total_mb = file_count * average_size_mb
total_gb = total_mb / 1024
total_megabits = total_mb * 8
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60
 
print("Student:", student_name)
print("Email:",student_email)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", average_size_gb * file_count)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
