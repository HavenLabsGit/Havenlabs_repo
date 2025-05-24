#!/usr/bin/env ruby

require 'rbconfig'

# Use RbConfig to get Ruby's config details
puts RbConfig::CONFIG['bindir']  # Ruby executables directory
