#!/usr/bin/env ruby


puts "Reading Celsius temperature value from data file..."
num = File.read("temp.dat")
farhrenheit = num.to_i
celsius = (farhrenheit - 32)/(9/5)
puts "The number is " + num
print "The farhenheit equivalent is "
print "Result: "
puts farhrenheit

print "Hello. Please enter a Celsius value: "
celsius = gets.to_i
farhrenheit = (celsius * 9 / 5) + 32
puts "Saving result to ouput file 'temp.out'"
fh = File.new("temp.out", "w")
fh.puts farhrenheit
fh.close
