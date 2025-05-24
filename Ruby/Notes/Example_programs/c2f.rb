#!/usr/bin/env ruby

print "Hello. Please enter a Celsius value: "
celsius = gets
farhrenheit = (celsius.to_i * 9 / 5) + 32
print "The farhenheit equivalent is "
print farhrenheit
puts "."
