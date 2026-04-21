// ─────────────────────────────────────────────────────────────────────────────
// MKS Auto Sales — Vehicle Data
// ─────────────────────────────────────────────────────────────────────────────
// HOW TO ADD MORE PHOTOS TO A CAR:
//   1. Create a subfolder inside Inventory, e.g.:  Inventory/2017 CADILLAC ATS/
//   2. Put photos inside: 1.jpg, 2.jpg, 3.jpg, etc.
//   3. Add the paths to that car's `images` array:
//      images: [
//        'Inventory/2017%20CADILLAC%20ATS.jpg',       ← main/thumbnail
//        'Inventory/2017%20CADILLAC%20ATS/2.jpg',
//        'Inventory/2017%20CADILLAC%20ATS/3.jpg',
//      ]
//
// HOW TO UPDATE A PRICE, MILEAGE, ETC:
//   Find the car by year/make/model below and edit the field.
//
// HOW TO ADD/REMOVE A CAR:
//   Copy any entry, paste it, update all fields, give it a unique id.
//   To remove, delete the entire { } block.
// ─────────────────────────────────────────────────────────────────────────────

const MKS_VEHICLES = [
  {
    id: 0,
    year: 2005, make: 'Ford', model: 'Thunderbird', trim: 'Deluxe Convertible',
    price: 8995, miles: 164778, type: 'Coupe', hot: false,
    engine: 'V8, 3.9L', drivetrain: 'RWD', transmission: 'Automatic',
    mpg: 'City 16 / Hwy 22', fuel: 'Gasoline',
    color: 'Red', interior: 'Black', body: 'Convertible',
    vin: '1FAHP60A85Y108651', stock: 'FT-2005',
    images: ['Inventory/2005%20FORD%20THUNDERBIRD.jpg', 'Inventory/2005%20FORD%20THUNDERBIRD/1.jpg', 'Inventory/2005%20FORD%20THUNDERBIRD/2.jpg', 'Inventory/2005%20FORD%20THUNDERBIRD/3.jpg', 'Inventory/2005%20FORD%20THUNDERBIRD/4.jpg', 'Inventory/2005%20FORD%20THUNDERBIRD/5.jpg']
  },
  {
    id: 1,
    year: 2006, make: 'BMW', model: '6 Series', trim: '650i Coupe',
    price: 8495, miles: 97000, type: 'Coupe', hot: false,
    engine: 'V8, 4.4L', drivetrain: 'RWD', transmission: 'Automatic',
    mpg: 'City 14 / Hwy 21', fuel: 'Gasoline',
    color: 'Silver', interior: 'Black', body: 'Coupe',
    vin: '', stock: '',
    images: ['Inventory/2006%20BMW%206%20SERIES.jpg']
  },
  {
    id: 2,
    year: 2008, make: 'Dodge', model: 'Ram 1500', trim: 'Quad Cab SLT',
    price: 6495, miles: 128000, type: 'Truck', hot: false,
    engine: 'V8, 5.7L HEMI', drivetrain: '4WD', transmission: 'Automatic',
    mpg: 'City 13 / Hwy 18', fuel: 'Gasoline',
    color: 'Gray', interior: 'Gray', body: 'Crew Cab Pickup',
    vin: '', stock: '',
    images: ['Inventory/2008%20DODGE%20RAM%201500%20QUAD%20CAB.jpg']
  },
  {
    id: 3,
    year: 2008, make: 'Infiniti', model: 'EX', trim: 'EX35 Journey',
    price: 4995, miles: 109000, type: 'SUV', hot: false,
    engine: 'V6, 3.5L', drivetrain: 'AWD', transmission: 'Automatic',
    mpg: 'City 17 / Hwy 24', fuel: 'Gasoline',
    color: 'Black', interior: 'Tan', body: 'SUV 4D',
    vin: '', stock: '',
    images: ['Inventory/2008%20INFINITI%20EX.jpg']
  },
  {
    id: 4,
    year: 2009, make: 'Infiniti', model: 'G', trim: 'G37 Sedan',
    price: 5495, miles: 104000, type: 'Sedan', hot: false,
    engine: 'V6, 3.7L', drivetrain: 'RWD', transmission: 'Automatic',
    mpg: 'City 17 / Hwy 25', fuel: 'Gasoline',
    color: 'Gray', interior: 'Black', body: 'Sedan 4D',
    vin: '', stock: '',
    images: ['Inventory/2009%20INFINITI%20G.jpg']
  },
  {
    id: 5,
    year: 2010, make: 'Mazda', model: 'CX-9', trim: 'Sport AWD',
    price: 6495, miles: 113000, type: 'SUV', hot: false,
    engine: 'V6, 3.7L', drivetrain: 'AWD', transmission: 'Automatic',
    mpg: 'City 16 / Hwy 22', fuel: 'Gasoline',
    color: 'White', interior: 'Tan', body: 'SUV 4D',
    vin: '', stock: '',
    images: ['Inventory/2010%20MAZDA%20CX-9.jpg']
  },
  {
    id: 6,
    year: 2010, make: 'Mercedes-Benz', model: 'GLK-Class', trim: 'GLK 350 4MATIC',
    price: 5995, miles: 154064, type: 'SUV', hot: false,
    engine: 'V6, 3.5L', drivetrain: 'RWD', transmission: 'Automatic',
    mpg: 'City 16 / Hwy 22', fuel: 'Gasoline',
    color: 'Black', interior: 'Black', body: 'GLK 350 Sport Utility 4D',
    vin: 'WDCGG5GB2AF459067', stock: '201020244',
    images: [
      'Inventory/2010%20MERCEDES-BENZ%20GLK-CLASS.jpg',
      'Inventory/2010%20MERCEDES-BENZ%20GLK-CLASS/1.jpg',
      'Inventory/2010%20MERCEDES-BENZ%20GLK-CLASS/2.jpg',
      'Inventory/2010%20MERCEDES-BENZ%20GLK-CLASS/3.jpg',
      'Inventory/2010%20MERCEDES-BENZ%20GLK-CLASS/4.jpg',
      'Inventory/2010%20MERCEDES-BENZ%20GLK-CLASS/5.jpg'
    ]
  },
  {
    id: 7,
    year: 2011, make: 'Cadillac', model: 'CTS', trim: '3.0L Luxury',
    price: 11995, miles: 88000, type: 'Sedan', hot: false,
    engine: 'V6, 3.0L', drivetrain: 'RWD', transmission: 'Automatic',
    mpg: 'City 17 / Hwy 28', fuel: 'Gasoline',
    color: 'Silver', interior: 'Black', body: 'Sedan 4D',
    vin: '', stock: '',
    images: ['Inventory/2011%20CADILLAC%20CTS.jpg']
  },
  {
    id: 8,
    year: 2011, make: 'Toyota', model: 'Corolla', trim: 'LE',
    price: 7495, miles: 105000, type: 'Sedan', hot: false,
    engine: '4-Cyl, 1.8L', drivetrain: 'FWD', transmission: 'Automatic',
    mpg: 'City 26 / Hwy 34', fuel: 'Gasoline',
    color: 'Silver', interior: 'Gray', body: 'Sedan 4D',
    vin: '', stock: '',
    images: ['Inventory/2011%20TOYOTA%20COROLLA.jpg']
  },
  {
    id: 9,
    year: 2012, make: 'Cadillac', model: 'SRX', trim: 'Luxury AWD',
    price: 7495, miles: 122627, type: 'SUV', hot: true,
    engine: 'V6, 3.6L Flex Fuel', drivetrain: 'AWD', transmission: 'Automatic',
    mpg: 'City 16 / Hwy 23', fuel: 'Gasoline',
    color: 'Gray', interior: 'Beige', body: 'Sport Utility 4D',
    vin: '3GYFNDE37CS568758', stock: 'CSRX-2012',
    images: [
      'Inventory/2012%20CADILLAC%20SRX.jpg',
      'Inventory/2012%20CADILLAC%20SRX/1.jpg',
      'Inventory/2012%20CADILLAC%20SRX/2.jpg',
      'Inventory/2012%20CADILLAC%20SRX/3.jpg',
      'Inventory/2012%20CADILLAC%20SRX/4.jpg',
      'Inventory/2012%20CADILLAC%20SRX/5.jpg'
    ]
  },
  {
    id: 10,
    year: 2012, make: 'Infiniti', model: 'G', trim: 'G37 Sedan',
    price: 8495, miles: 97000, type: 'Sedan', hot: false,
    engine: 'V6, 3.7L', drivetrain: 'RWD', transmission: 'Automatic',
    mpg: 'City 17 / Hwy 25', fuel: 'Gasoline',
    color: 'Black', interior: 'Black', body: 'Sedan 4D',
    vin: '', stock: '',
    images: ['Inventory/2012%20INFINITI%20G.jpg']
  },
  {
    id: 11,
    year: 2012, make: 'Lexus', model: 'IS', trim: 'IS 250 AWD',
    price: 9995, miles: 96000, type: 'Sedan', hot: false,
    engine: 'V6, 2.5L', drivetrain: 'AWD', transmission: 'Automatic',
    mpg: 'City 19 / Hwy 27', fuel: 'Gasoline',
    color: 'White', interior: 'Black', body: 'Sedan 4D',
    vin: '', stock: '',
    images: ['Inventory/2012%20LEXUS%20IS.jpg']
  },
  {
    id: 12,
    year: 2013, make: 'BMW', model: '3 Series', trim: '328i xDrive',
    price: 10995, miles: 79000, type: 'Sedan', hot: false,
    engine: '4-Cyl, Turbo, 2.0L', drivetrain: 'AWD', transmission: 'Automatic',
    mpg: 'City 22 / Hwy 33', fuel: 'Gasoline',
    color: 'Blue', interior: 'Black', body: 'Sedan 4D',
    vin: '', stock: '',
    images: ['Inventory/2013%20BMW%203%20SERIES.jpg']
  },
  {
    id: 13,
    year: 2013, make: 'Honda', model: 'Accord', trim: 'EX-L V6',
    price: 9495, miles: 102000, type: 'Sedan', hot: false,
    engine: 'V6, 3.5L', drivetrain: 'FWD', transmission: 'Automatic',
    mpg: 'City 21 / Hwy 30', fuel: 'Gasoline',
    color: 'Gray', interior: 'Beige', body: 'Sedan 4D',
    vin: '', stock: '',
    images: ['Inventory/2013%20HONDA%20ACCORD.jpg']
  },
  {
    id: 14,
    year: 2013, make: 'Volkswagen', model: 'Touareg', trim: 'V6 Sport AWD',
    price: 12495, miles: 88000, type: 'SUV', hot: false,
    engine: 'V6, 3.6L', drivetrain: 'AWD', transmission: 'Automatic',
    mpg: 'City 17 / Hwy 23', fuel: 'Gasoline',
    color: 'Black', interior: 'Black', body: 'SUV 4D',
    vin: '', stock: '',
    images: ['Inventory/2013%20VOLKSWAGEN%20TOUAREG.jpg']
  },
  {
    id: 15,
    year: 2014, make: 'Toyota', model: 'RAV4', trim: 'XLE AWD',
    price: 8495, miles: 87000, type: 'SUV', hot: false,
    engine: '4-Cyl, 2.5L', drivetrain: 'AWD', transmission: 'Automatic',
    mpg: 'City 24 / Hwy 31', fuel: 'Gasoline',
    color: 'Silver', interior: 'Gray', body: 'SUV 4D',
    vin: '', stock: '',
    images: ['Inventory/2014%20TOYOTA%20RAV4.jpg']
  },
  {
    id: 16,
    year: 2015, make: 'Chrysler', model: '200', trim: 'Limited FWD',
    price: 7995, miles: 95000, type: 'Sedan', hot: false,
    engine: '4-Cyl, 2.4L', drivetrain: 'FWD', transmission: 'Automatic',
    mpg: 'City 23 / Hwy 36', fuel: 'Gasoline',
    color: 'White', interior: 'Black', body: 'Sedan 4D',
    vin: '', stock: '',
    images: ['Inventory/2015%20CHRYSLER%20200.jpg']
  },
  {
    id: 17,
    year: 2016, make: 'Ford', model: 'F-150', trim: 'Super Cab XLT',
    price: 14995, miles: 163323, type: 'Truck', hot: true,
    engine: 'V8, 5.0L Flex Fuel', drivetrain: '4WD', transmission: 'Automatic',
    mpg: 'City 15 / Hwy 21', fuel: 'Gasoline',
    color: 'White', interior: 'Gray', body: 'XL Pickup 4D 6 1/2 FT',
    vin: '1FTFX1EF6GKD96832', stock: 'F-2016',
    images: [
      'Inventory/2016%20FORD%20F150%20SUPER%20CAB.jpg',
      'Inventory/2016%20FORD%20F150%20SUPER%20CAB/1.jpg',
      'Inventory/2016%20FORD%20F150%20SUPER%20CAB/2.jpg',
      'Inventory/2016%20FORD%20F150%20SUPER%20CAB/3.jpg',
      'Inventory/2016%20FORD%20F150%20SUPER%20CAB/4.jpg',
      'Inventory/2016%20FORD%20F150%20SUPER%20CAB/5.jpg'
    ]
  },
  {
    id: 18,
    year: 2016, make: 'Jeep', model: 'Patriot', trim: 'Sport 4WD',
    price: 6495, miles: 79000, type: 'SUV', hot: false,
    engine: '4-Cyl, 2.4L', drivetrain: '4WD', transmission: 'Automatic',
    mpg: 'City 21 / Hwy 26', fuel: 'Gasoline',
    color: 'Red', interior: 'Black', body: 'SUV 4D',
    vin: '', stock: '',
    images: ['Inventory/2016%20JEEP%20PATRIOT.jpg']
  },
  {
    id: 19,
    year: 2016, make: 'Kia', model: 'Sorento', trim: 'LX AWD',
    price: 8495, miles: 74000, type: 'SUV', hot: false,
    engine: '4-Cyl, 2.4L', drivetrain: 'AWD', transmission: 'Automatic',
    mpg: 'City 20 / Hwy 27', fuel: 'Gasoline',
    color: 'White', interior: 'Black', body: 'SUV 4D',
    vin: '', stock: '',
    images: ['Inventory/2016%20KIA%20SORENTO.jpg']
  },
  {
    id: 20,
    year: 2016, make: 'Scion', model: 'iA', trim: 'Base Sedan',
    price: 9495, miles: 65000, type: 'Sedan', hot: false,
    engine: '4-Cyl, 1.3L', drivetrain: 'FWD', transmission: 'Automatic',
    mpg: 'City 33 / Hwy 42', fuel: 'Gasoline',
    color: 'Black', interior: 'Black', body: 'Sedan 4D',
    vin: '', stock: '',
    images: ['Inventory/2016%20SCION%20IA.jpg']
  },
  {
    id: 21,
    year: 2017, make: 'Cadillac', model: 'ATS', trim: 'Luxury Sedan',
    price: 11995, miles: 98489, type: 'Sedan', hot: true,
    engine: '4-Cyl, Turbo, 2.0L', drivetrain: 'RWD', transmission: 'Automatic',
    mpg: 'City 22 / Hwy 31', fuel: 'Gasoline',
    color: 'Red', interior: 'Black', body: 'Luxury Sedan 4D',
    vin: '1G6AB5RX5H0190324', stock: 'CA-2017',
    images: [
      'Inventory/2017%20CADILLAC%20ATS.jpg',
      'Inventory/2017%20CADILLAC%20ATS/1.jpg',
      'Inventory/2017%20CADILLAC%20ATS/2.jpg',
      'Inventory/2017%20CADILLAC%20ATS/3.jpg',
      'Inventory/2017%20CADILLAC%20ATS/4.jpg',
      'Inventory/2017%20CADILLAC%20ATS/5.jpg'
    ]
  },
  {
    id: 22,
    year: 2018, make: 'Ford', model: 'Transit', trim: 'Cab & Chassis',
    price: 19995, miles: 94000, type: 'Van', hot: false,
    engine: 'V6, 3.7L', drivetrain: 'RWD', transmission: 'Automatic',
    mpg: 'City 15 / Hwy 20', fuel: 'Gasoline',
    color: 'White', interior: 'Gray', body: 'Cab & Chassis',
    vin: '', stock: '',
    images: ['Inventory/2018%20FORD%20TRANSIT%20CAB%20%26%20CHASSIS.jpg']
  },
  {
    id: 23,
    year: 2018, make: 'Mercedes-Benz', model: 'Sprinter', trim: '2500 Cargo Van',
    price: 24995, miles: 85000, type: 'Van', hot: false,
    engine: '4-Cyl, Diesel, 2.1L', drivetrain: 'RWD', transmission: 'Automatic',
    mpg: 'City 15 / Hwy 22', fuel: 'Diesel',
    color: 'White', interior: 'Gray', body: 'Cargo Van',
    vin: '', stock: '',
    images: ['Inventory/2018%20MERCEDES-BENZ%20SPRINTER%202500%20CARGO.jpg']
  },
  {
    id: 24,
    year: 2018, make: 'Toyota', model: 'Corolla', trim: 'LE CVT',
    price: 10995, miles: 55000, type: 'Sedan', hot: false,
    engine: '4-Cyl, 1.8L', drivetrain: 'FWD', transmission: 'Automatic',
    mpg: 'City 28 / Hwy 36', fuel: 'Gasoline',
    color: 'Silver', interior: 'Black', body: 'Sedan 4D',
    vin: '', stock: '',
    images: ['Inventory/2018%20TOYOTA%20COROLLA.jpg']
  },
  {
    id: 25,
    year: 2019, make: 'Dodge', model: 'Challenger', trim: 'SXT Coupe 2D',
    price: 16495, miles: 110157, type: 'Coupe', hot: true,
    engine: 'V6, 3.6L', drivetrain: 'RWD', transmission: 'Automatic',
    mpg: 'City 19 / Hwy 30', fuel: 'Gasoline',
    color: 'Gray', interior: 'Gray', body: 'SXT Coupe 2D',
    vin: '2C3CDZAG5KH712606', stock: '1925',
    images: [
      'Dodge%20Challanger/2019%20DODGE%20CHALLENGER.jpg',
      'Dodge%20Challanger/2019%20DODGE%20CHALLENGER%20SIDE.jpg',
      'Dodge%20Challanger/2019%20DODGE%20CHALLENGER%20SIDE%202.jpg',
      'Dodge%20Challanger/2019%20DODGE%20CHALLENGER%20SIDE%203.jpg',
      'Dodge%20Challanger/2019%20DODGE%20CHALLENGER%20RIGTH%20SIDE.jpg',
      'Dodge%20Challanger/2019%20DODGE%20CHALLENGER%20INSIDE.jpg',
      'Dodge%20Challanger/2019%20DODGE%20CHALLENGER%20iNSIDE%202.jpg',
      'Dodge%20Challanger/2019%20DODGE%20CHALLENGER%20iNSIDE%203.jpg',
      'Dodge%20Challanger/2019%20DODGE%20CHALLENGER%20INSIDE%204.jpg',
      'Dodge%20Challanger/2019%20DODGE%20CHALLENGER%20INSIDE%205.jpg',
      'Dodge%20Challanger/2019%20DODGE%20CHALLENGER%20INSIDE%206.jpg',
      'Dodge%20Challanger/2019%20DODGE%20CHALLENGER%20INSIDE%207.jpg',
    ]
  },
  {
    id: 26,
    year: 2019, make: 'Kia', model: 'Sportage', trim: 'LX AWD',
    price: 9995, miles: 58000, type: 'SUV', hot: false,
    engine: '4-Cyl, 2.4L', drivetrain: 'AWD', transmission: 'Automatic',
    mpg: 'City 23 / Hwy 30', fuel: 'Gasoline',
    color: 'Blue', interior: 'Black', body: 'SUV 4D',
    vin: '', stock: '',
    images: ['Inventory/2019%20KIA%20SPORTAGE.jpg']
  },
];

// Which 4 cars show in "Featured Vehicles" on the home page (use vehicle id values)
const MKS_FEATURED_IDS = [21, 25, 17, 9]; // ATS, Challenger, F-150, Cadillac SRX
