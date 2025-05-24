const predef = require("./tools/predef");
const meta = require("./tools/meta");
const {px, du, op} = require('./tools/graphics');

// Global variables
color = '';
pixel_y = 0;
silverbullet_flag = false;
powerhour_flag = false;
killzone_flag = false;

function silverBulletLines(date_time_value){

    // London Silver Bullet 3AM Est
    if (date_time_value instanceof Date && !isNaN(date_time_value)) {
       if (date_time_value.getUTCHours() >= 8 && date_time_value.getUTCHours() <= 9  && silverbullet_flag == true) {


            return true;
        }

               // New York Morning Silver Bullet
        else if (date_time_value.getUTCHours() >= 15 && (date_time_value.getUTCHours() <= 16 && silverbullet_flag == true) {

            return true;
        }

               // New York Afternoon Silver Bullet
        else if (date_time_value.getUTCHours() >= 19 && (date_time_value.getUTCHours() <= 20 && silverbullet_flag == true) {

            return true;
        }

               // Power hour
        else if ((date_time_value.getUTCHours() >= 14 && date_time_value.getUTCMinutes() >= 30) && ((date_time_value.getUTCHours() <= 15 && date_time_value.getUTCMinutes() <= 30 && powerhour_flag == true) {

            return true;


        // Power hour
        else if (date_time_value.getUTCHours() === 21 && date_time_value.getUTCMinutes() === 0 && powerhour_flag == true) {

            return true;
        }
            // Power hour
        else if (date_time_value.getUTCHours() === 22 && date_time_value.getUTCMinutes() === 0  && powerhour_flag == true) {

            return true;
        }

        // London KillZone
        else if (date_time_value.getUTCHours() === 10 && date_time_value.getUTCMinutes() === 0 && killzone_flag == true) {

            return true;
        }
            // London Killzone
        else if (date_time_value.getUTCHours() === 13 && date_time_value.getUTCMinutes() === 0  && killzone_flag == true) {

            return true;
        }




    }

    else {
       console.log("ERROR")
            }
        }

function SilverBulletText(date_time_value){

     // London Silver Bullet 3AM Est
    if (date_time_value instanceof Date && !isNaN(date_time_value)) {
     if (date_time_value.getUTCHours() === 8 && date_time_value.getUTCMinutes() === 0 && silverbullet_flag == true) {

            color = '#C0C0C0';
            pixel_y = 200;

            return "3 - 4 AM NY Silverbullet";
        }


          else if (date_time_value.getUTCHours() === 9 && date_time_value.getUTCMinutes() === 0 && silverbullet_flag == true) {

            color = '#C0C0C0';

            return "";
        }

        else if (date_time_value.getUTCHours() === 15 && date_time_value.getUTCMinutes() === 0 && silverbullet_flag == true) {

            color = '#C0C0C0';
            pixel_y = 200;

            return "10 - 11 AM\n\t\tNY\nSilverbullet";
        }

        else if (date_time_value.getUTCHours() === 16 && date_time_value.getUTCMinutes() === 0 && silverbullet_flag == true) {

            color = '#C0C0C0';

            return "";
        }

        // New York Morning Silver Bullet
        else if (date_time_value.getUTCHours() === 19 && date_time_value.getUTCMinutes() === 0 && silverbullet_flag == true) {

            color = '#C0C0C0';
            pixel_y = 200;

            return "2 - 3 PM\n\tNY\nSilverbullet";
        }

          // Power hour
        else if (date_time_value.getUTCHours() === 14 && date_time_value.getUTCMinutes() === 30 && powerhour_flag == true) {

            color = '#619262';
            pixel_y = 140;

            return "9:30 - 10:30\n NY Power Hour";
        }

         else if (date_time_value.getUTCHours() === 15 && date_time_value.getUTCMinutes() === 30 && powerhour_flag == true) {

            color = '#619262';

            return "";
        }
        // Power hour
        else if (date_time_value.getUTCHours() === 20 && date_time_value.getUTCMinutes() === 0 && powerhour_flag == true) {

            color = '#619262';
            pixel_y = 140;

            return "3:00 - 4:00 PM\n NY Power Hour";
        }
            // Power hour
        else if (date_time_value.getUTCHours() === 21 && date_time_value.getUTCMinutes() === 0  && powerhour_flag == true) {
            color = '#619262';

            return "";
        }


        // London KillZone
        else if (date_time_value.getUTCHours() === 10 && date_time_value.getUTCMinutes() === 0 && killzone_flag == true) {

            color = '#FB4934'
            return "2 - 5 AM\n London Killzone";
        }
            // London Killzone
        else if (date_time_value.getUTCHours() === 13 && date_time_value.getUTCMinutes() === 0  && killzone_flag == true) {

            color = '#FB4934'
            return "";
        }


    }
}


class ImportantTimes {

    init(){


    }

   map(d) {


        console.log(d.index())


        const times = d.timestamp();

        const verticalDraw = silverBulletLines(times)

        const location = SilverBulletText(times);

        if (this.props.SilverBullet == true){


            silverbullet_flag = true;

            }

        else {
            silverbullet_flag = false;
        }


        if (this.props.PowerHour == true){

            powerhour_flag = true;

            }

        else{
            powerhour_flag = false;
        }

        return {
            graphics: verticalDraw && {
                items: [
                    {
                         tag: 'LineSegments',
                         key: 'lines',

                          lines: [
                             {
                           tag: 'Line',
                            a: {
                              x: du(d.index()),
                              y: du(0),
                                   },
                            b: {
                              x: du(d.index()),
                              y: du(0)
                                  },
                       infiniteStart: true,
                       infiniteEnd: true
                        }
                       ],
                   lineStyle: {
                 lineWidth: 2,
              color: color
                   }

                 },
                 {
                 tag: 'Shapes',
                 key: 'rects',

                 //the rectangle is a primitve
                 primitives: [
                     {
                         tag: 'Rectangle',
                         position: {
                             x: du(d.index()),
                             y: op(du(d.low()), '+', px(40)),
                         },
                         size: {
                             height: px(10),
                             width: px(4)
                         }
                     }
                 ],
                 fillStyle: {
                     color: color
                 }
             },

               {

                tag: "Text",
                key: "ex",

                point: {
                    x: op(du(d.index()), '-', px(-10)),
                    y: du(20),
            },
            text: location,
            style: { fontSize: 18, fontWeight: "bold", fill: '#FB4934' },
            textAlignment: "rightMiddle"

                },

            ],

        }

    }

    }

}


module.exports = {
    name: "Rectangle Zones",
    description: "ICT Rectangle Zones",
    params: {
        SilverBullet: predef.paramSpecs.bool(true),
        PowerHour: predef.paramSpecs.bool(true),
        Killzone: predef.paramSpecs.bool(true)
    },
    calculator: ImportantTimes,
    tags: ["ICT"],
}
