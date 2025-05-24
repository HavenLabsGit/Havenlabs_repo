obj = Object.new
puts "The id of obj is #{obj.object_id}."
str = "String are objects too, and this is a string!"
puts "The id of the string object str is #{str.object_id}."
puts "And the id of the integer 100 is #{100.object_id}."

a = Object.new
b = a
puts "The id of a is #{a.object_id}, and the id of b is #{b.object_id}."
